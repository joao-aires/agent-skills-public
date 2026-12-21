#!/usr/bin/env python3
"""Find pages of a specified prototype that bypass its design system.

Usage: drift_check.py <prototype-dir> [--assets assets] [--json]

Looks at every HTML page under <prototype-dir> except the design-system catalogue
(design-system.html) and anything under the assets folder, and reports:

  raw-colour     a colour written in a page <style> block or style attribute: a #hex value,
                 a colour function (rgb(), hsl(), oklch(), color(), color-mix(), ...) or a
                 CSS named colour such as `red`; pages use tokens, so new colours belong in
                 the design system
  ds-restyle     a page <style> rule that names a class the design system defines and sets
                 how it looks (colour, background, border, radius, shadow, font, padding...),
                 or a style attribute that does the same on an element with such a class;
                 layout-only properties (display, grid, flex, gap, size, margin, position)
                 and custom properties (--name) are allowed
  foreign-style  a <link rel="stylesheet"> whose target is outside the assets folder,
                 including remote URLs; pages link only the design system's stylesheets
  inline-data    an inline <script> that looks like it holds records (three or more `id`
                 keys); pages read data from the mock-data module

A recorded exception is skipped: a `drift-ok: <reason>` comment inside a CSS rule, or a
CSS comment holding `drift-ok` on the line directly above the rule's selector.

Files are read as UTF-8. Exit code 0 when nothing is found, 1 when there are findings,
2 on a usage error.

Limits. The checks read the HTML text; they do not render it. A finding is a prompt to
look, and a clean result does not prove the pages match the design system.
  - Styles set from JavaScript, @import rules and colours in SVG attributes (fill,
    stroke) are not inspected.
  - A named colour is matched as a bare word in a declaration value, so a font or an
    animation called `tan` or `gold` is reported too.
  - Design-system classes come from the selectors in the assets' .css files. A class
    styled only from JavaScript is unknown, and a page class that shares a name with a
    design-system class counts as one.
  - A hand-built copy of a component that uses only tokens and page-owned classes
    passes; compare such pages with what the component functions render.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

# CSS Color Module Level 4 named colours, without transparent and currentcolor.
NAMED_COLOURS = frozenset("""
aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue blueviolet
brown burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk crimson cyan
darkblue darkcyan darkgoldenrod darkgray darkgreen darkgrey darkkhaki darkmagenta
darkolivegreen darkorange darkorchid darkred darksalmon darkseagreen darkslateblue
darkslategray darkslategrey darkturquoise darkviolet deeppink deepskyblue dimgray dimgrey
dodgerblue firebrick floralwhite forestgreen fuchsia gainsboro ghostwhite gold goldenrod gray
green greenyellow grey honeydew hotpink indianred indigo ivory khaki lavender lavenderblush
lawngreen lemonchiffon lightblue lightcoral lightcyan lightgoldenrodyellow lightgray
lightgreen lightgrey lightpink lightsalmon lightseagreen lightskyblue lightslategray
lightslategrey lightsteelblue lightyellow lime limegreen linen magenta maroon
mediumaquamarine mediumblue mediumorchid mediumpurple mediumseagreen mediumslateblue
mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream mistyrose moccasin
navajowhite navy oldlace olive olivedrab orange orangered orchid palegoldenrod palegreen
paleturquoise palevioletred papayawhip peachpuff peru pink plum powderblue purple rebeccapurple
red rosybrown royalblue saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue
slateblue slategray slategrey snow springgreen steelblue tan teal thistle tomato turquoise
violet wheat white whitesmoke yellow yellowgreen
""".split())

COLOUR = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch|hwb|color|color-mix)\(", re.I)
WORD = re.compile(r"(?<![\w-])[a-zA-Z]+(?![\w-])")
STRINGS_AND_URLS = re.compile(r"\"[^\"]*\"|'[^']*'|\burl\([^)]*\)", re.I)
STYLE_BLOCK = re.compile(r"<style\b[^>]*>(.*?)</style>", re.S | re.I)
TAG = re.compile(r"<[a-zA-Z][\w-]*\b[^>]*>", re.S)
ATTR = re.compile(r"""([\w:-]+)\s*=\s*("[^"]*"|'[^']*'|[^\s"'>]+)""", re.S)
INLINE_SCRIPT = re.compile(r"<script\b(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S | re.I)
CLASS_IN_SELECTOR = re.compile(r"\.(-?[_a-zA-Z][\w-]*)")
ID_KEY = re.compile(r"""(?:["']id["']|\bid)\s*:""")
COMMENT = re.compile(r"/\*.*?\*/", re.S)
LAYOUT = re.compile(r"^(?:display|grid(?:-[\w-]+)?|flex(?:-[\w-]+)?|gap|row-gap|column-gap|order|"
                    r"align-[\w-]+|justify-[\w-]+|place-[\w-]+|(?:min-|max-)?(?:width|height)|"
                    r"inline-size|block-size|margin(?:-[\w-]+)?|position|inset|top|right|bottom|left|"
                    r"z-index|overflow(?:-[xy])?|box-sizing|visibility|contain|aspect-ratio)$")
RULE = re.compile(r"([^{}@;]+)\{([^{}]*)\}")


def read(path):
    return path.read_text(encoding="utf-8", errors="replace")


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def blank_comments(css, keep_markers=True):
    """Blank out comments, keeping line breaks so offsets and lines stay valid.

    Comments holding drift-ok stay readable unless keep_markers is false."""
    def repl(m):
        text = m.group(0)
        return text if keep_markers and "drift-ok" in text else re.sub(r"[^\n]", " ", text)
    return COMMENT.sub(repl, css)


def marked_above(prelude):
    """True when a drift-ok comment sits on the selector's first line or the line above it."""
    lines = prelude.rstrip().split("\n")
    first = next((i for i, line in enumerate(lines) if line.strip() and "drift-ok" not in line), len(lines) - 1)
    return any("drift-ok" in line for line in lines[max(first - 1, 0):first + 1])


def css_rules(css):
    """Yield (selector, offset, body, exempt) for each innermost rule, including those inside @media."""
    for m in RULE.finditer(blank_comments(css)):
        prelude = m.group(1)
        selector = COMMENT.sub(" ", prelude).strip()
        if selector and not re.match(r"^(?:from|to|\d)", selector):
            start = prelude.find(selector.split()[0]) if selector else 0
            exempt = "drift-ok" in m.group(2) or ("drift-ok" in prelude and marked_above(prelude))
            yield selector, m.start(1) + max(start, 0), m.group(2), exempt


def declarations(body):
    """Return (property, value) pairs with lower-cased properties and comments removed."""
    pairs = []
    for decl in COMMENT.sub(" ", body).split(";"):
        if ":" in decl:
            prop, value = decl.split(":", 1)
            pairs.append((prop.strip().lower(), value.strip()))
    return pairs


def colours_in(css_text):
    """Colour literals in a run of declarations: hex values, colour functions and named colours."""
    found = [m.group(0) for m in COLOUR.finditer(css_text)]
    for prop, value in declarations(css_text):
        if prop.startswith("--"):
            continue
        value = STRINGS_AND_URLS.sub(" ", value)
        found += [word for word in WORD.findall(value) if word.lower() in NAMED_COLOURS]
    return found


def visual_properties(body):
    return sorted({p for p, _ in declarations(body) if not p.startswith("--") and not LAYOUT.match(p)})


def design_system_classes(assets):
    classes = set()
    for css in assets.rglob("*.css"):
        for selector, _, _, _ in css_rules(read(css)):
            classes.update(CLASS_IN_SELECTOR.findall(selector))
    return classes


def attributes(tag):
    return {name.lower(): value.strip("\"'") for name, value in ATTR.findall(tag)}


def outside_assets(page, href, assets):
    parsed = urlparse(href)
    if parsed.scheme or parsed.netloc:
        return True
    target = (page.parent / parsed.path).resolve()
    return assets.resolve() not in target.parents


def check_page(page, ds_classes, assets=None):
    text = read(page)
    findings = []

    def add(kind, index, detail):
        findings.append({"file": str(page), "line": line_of(text, index), "kind": kind, "detail": detail})

    for block in STYLE_BLOCK.finditer(text):
        css, base = block.group(1), block.start(1)
        for selector, offset, body, exempt in css_rules(css):
            if exempt:
                continue
            for colour in colours_in(blank_comments(body, keep_markers=False)):
                add("raw-colour", base + offset, f"{colour} in {selector[:60]}")
            hit = sorted(set(CLASS_IN_SELECTOR.findall(selector)) & ds_classes)
            visual = visual_properties(body)
            if hit and visual:
                add("ds-restyle", base + offset,
                    f"{selector[:60]} sets {', '.join(visual[:4])} (design-system class: {', '.join(hit)})")

    for tag in TAG.finditer(text):
        attrs = attributes(tag.group(0))
        style = attrs.get("style")
        if style is not None:
            for colour in colours_in(style):
                add("raw-colour", tag.start(), f"{colour} in a style attribute")
            hit = sorted(set(attrs.get("class", "").split()) & ds_classes)
            visual = visual_properties(style)
            if hit and visual:
                add("ds-restyle", tag.start(),
                    f"style attribute sets {', '.join(visual[:4])} (design-system class: {', '.join(hit)})")
        href = attrs.get("href")
        if assets is not None and href and "stylesheet" in attrs.get("rel", "").lower().split() \
                and outside_assets(page, href, assets):
            add("foreign-style", tag.start(), f"links {href}")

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
    findings = [f for page in pages for f in check_page(page, ds_classes, assets)]

    if args.json:
        print(json.dumps({"pages": len(pages), "findings": findings}, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']}: {f['kind']}: {f['detail']}")
        print(f"{len(pages)} pages checked, {len(findings)} findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
