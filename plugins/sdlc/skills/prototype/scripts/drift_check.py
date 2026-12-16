#!/usr/bin/env python3
"""Find pages of a specified prototype that bypass its design system.

Usage: drift_check.py <prototype-dir> [--assets assets] [--json]

Looks at every HTML page under <prototype-dir> except the design-system catalogue
(design-system.html) and anything under the assets folder, and reports:

  raw-colour    a colour value (#hex, rgb(), hsl(), oklch(), ...) in a page <style> block or
                style attribute; pages use tokens, so new colours belong in the design system
  ds-restyle    a page <style> rule that names a class the design system defines and sets
                how it looks (colour, background, border, radius, shadow, font, padding...);
                layout-only rules (display, grid, flex, gap, size, margin, position) are allowed
  inline-data   an inline <script> that looks like it holds records (three or more `id`
                keys); pages read data from the mock-data module

A rule containing the comment `drift-ok: <reason>` is a recorded exception and is skipped.

Exit code 0 when nothing is found, 1 when there are findings, 2 on a usage error.
The checks are heuristics: a finding is a prompt to look, and hand-built copies of a
component still need a visual comparison.
"""
import argparse
import json
import re
import sys
from pathlib import Path

COLOUR = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch|hwb|color)\(")
STYLE_BLOCK = re.compile(r"<style\b[^>]*>(.*?)</style>", re.S | re.I)
STYLE_ATTR = re.compile(r"\bstyle\s*=\s*(\"[^\"]*\"|'[^']*')", re.I)
INLINE_SCRIPT = re.compile(r"<script\b(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S | re.I)
CLASS_IN_SELECTOR = re.compile(r"\.(-?[_a-zA-Z][\w-]*)")
ID_KEY = re.compile(r"""(?:["']id["']|\bid)\s*:""")
COMMENT = re.compile(r"/\*.*?\*/", re.S)


def line_of(text, index):
    return text.count("\n", 0, index) + 1


LAYOUT = re.compile(r"^(?:display|grid(?:-[\w-]+)?|flex(?:-[\w-]+)?|gap|row-gap|column-gap|order|"
                    r"align-[\w-]+|justify-[\w-]+|place-[\w-]+|(?:min-|max-)?(?:width|height)|"
                    r"inline-size|block-size|margin(?:-[\w-]+)?|position|inset|top|right|bottom|left|"
                    r"z-index|overflow(?:-[xy])?|box-sizing|visibility|contain|aspect-ratio)$")
RULE = re.compile(r"([^{}@;]+)\{([^{}]*)\}")


def blank_comments(css, keep_markers=True):
    """Replace comments with spaces (offsets stay valid); keep drift-ok markers readable."""
    def repl(m):
        text = m.group(0)
        return text if keep_markers and "drift-ok" in text else " " * len(text)
    return COMMENT.sub(repl, css)


def css_rules(css):
    """Yield (selector, offset, body) for each innermost rule, including those inside @media."""
    for m in RULE.finditer(blank_comments(css)):
        selector = m.group(1).strip()
        if selector and not re.match(r"^(?:from|to|\d)", selector):
            yield selector, m.start(1) + (len(m.group(1)) - len(m.group(1).lstrip())), m.group(2)


def properties(body):
    return [d.split(":", 1)[0].strip().lower() for d in COMMENT.sub(" ", body).split(";") if ":" in d]


def design_system_classes(assets):
    classes = set()
    for css in assets.rglob("*.css"):
        for selector, _, _ in css_rules(css.read_text(errors="replace")):
            classes.update(CLASS_IN_SELECTOR.findall(selector))
    return classes


def check_page(page, ds_classes):
    text = page.read_text(errors="replace")
    findings = []

    def add(kind, index, detail):
        findings.append({"file": str(page), "line": line_of(text, index), "kind": kind, "detail": detail})

    for block in STYLE_BLOCK.finditer(text):
        css, base = block.group(1), block.start(1)
        for selector, offset, body in css_rules(css):
            if "drift-ok" in body:
                continue
            for colour in COLOUR.finditer(blank_comments(body, keep_markers=False)):
                add("raw-colour", base + offset, f"{colour.group(0)} in {selector[:60]}")
            hit = sorted(set(CLASS_IN_SELECTOR.findall(selector)) & ds_classes)
            visual = sorted({p for p in properties(body) if not p.startswith("--") and not LAYOUT.match(p)})
            if hit and visual:
                add("ds-restyle", base + offset,
                    f"{selector[:60]} sets {', '.join(visual[:4])} (design-system class: {', '.join(hit)})")
    for attr in STYLE_ATTR.finditer(text):
        for colour in COLOUR.finditer(attr.group(1)):
            add("raw-colour", attr.start(1) + colour.start(), colour.group(0))
    for script in INLINE_SCRIPT.finditer(text):
        ids = ID_KEY.findall(script.group(1))
        if len(ids) >= 3:
            add("inline-data", script.start(1), f"{len(ids)} id keys in an inline script")
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("prototype_dir", type=Path)
    parser.add_argument("--assets", default="assets", help="design-system folder, relative to prototype_dir")
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    args = parser.parse_args(argv)

    root = args.prototype_dir
    assets = root / args.assets
    if not root.is_dir() or not assets.is_dir():
        print(f"drift_check: need a prototype folder containing {args.assets}/", file=sys.stderr)
        return 2

    ds_classes = design_system_classes(assets)
    pages = [p for p in sorted(root.rglob("*.html"))
             if p.name != "design-system.html" and assets not in p.parents]
    findings = [f for page in pages for f in check_page(page, ds_classes)]

    if args.json:
        print(json.dumps({"pages": len(pages), "findings": findings}, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']}: {f['kind']}: {f['detail']}")
        print(f"{len(pages)} pages checked, {len(findings)} findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
