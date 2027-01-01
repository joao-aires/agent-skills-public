#!/usr/bin/env python3
"""Check maintained links, selected/all inventories and independently packaged resources."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import unicodedata
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit

try:
    from upstream_sources import load_sources
    from build_plugins import GENERATED_FILES, adapt_skill, claude_manifest, cursor_manifest
except ModuleNotFoundError:
    from scripts.upstream_sources import load_sources
    from scripts.build_plugins import GENERATED_FILES, adapt_skill, claude_manifest, cursor_manifest

ROOT = Path(__file__).resolve().parents[1]


def prose(text):
    """Exclude fenced examples from documentation links and headings."""
    lines, fence = [], None
    for line in text.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            value = marker[1]
            if fence is None:
                fence = value
            elif value[0] == fence[0] and len(value) >= len(fence):
                fence = None
            continue
        if fence is None:
            lines.append(line)
    return "\n".join(lines)


def without_inline_code(text):
    """Inline code is example text, not a link: `![alt](./x.png)`."""
    return re.sub(r"`[^`\n]*`", "", text)


def anchors(text):
    counts, result = Counter(), set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", prose(text), re.M):
        heading = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", heading)
        heading = re.sub(r"<[^>]*>", "", heading).lower().replace(" ", "-")
        slug = "".join(c for c in heading if c in "-_" or unicodedata.category(c)[0] in "LN")
        number = counts[slug]
        counts[slug] += 1
        result.add(slug + (f"-{number}" if number else ""))
    result.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)', text))
    return result


def maintained_documents(root):
    managed = {root / s['destination'] for s in load_sources(root, verify=False)}
    documents = {root / "README.md", root / "AGENTS.md",
                 root / "CONTRIBUTING.md", root / "SECURITY.md", root / "CHANGELOG.md",
                 root / "evals" / "README.md",
                 *(root / "docs").rglob("*.md"), *(root / "examples").rglob("*.md"),
                 *root.glob("plugins/*/*.md"), *root.glob("plugins/*/skills/*/**/*.md")}
    return sorted(d for d in documents
                  if d.exists() and not any(parent in managed for parent in d.parents))


def relative_links(document):
    """Yield (value, resolved target, fragment) for local Markdown links and definitions."""
    text = without_inline_code(prose(document.read_text()))
    values = re.findall(r"!?\[[^]\n]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", text)
    values += re.findall(r"^\s*\[[^]]+\]:\s*<?([^\s>]+)>?", text, re.M)
    for value in values:
        link = urlsplit(value.strip("<>"))
        if link.scheme or link.netloc:
            continue
        target = (document.parent / unquote(link.path)).resolve() if link.path else document
        yield value, target, link.fragment


def check_svg_xml(root):
    """Reject invalid maintained SVG sources before they reach generated docs."""
    errors = []
    for asset in sorted((root / "docs/images").glob("*.svg")):
        try:
            document = ET.parse(asset)
        except ET.ParseError as exc:
            errors.append(f"{asset.relative_to(root)}: invalid SVG XML: {exc}")
            continue
        if document.getroot().tag != "{http://www.w3.org/2000/svg}svg":
            errors.append(f"{asset.relative_to(root)}: invalid SVG root element")
    return errors


RETIRED_NAMES = "scripts/retired-skill-names.txt"


def retired_names(root):
    """Old skill names from the maintained list that backs the CHANGELOG migration notes."""
    lines = (root / RETIRED_NAMES).read_text().splitlines()
    return {line.strip() for line in lines if line.strip() and not line.startswith("#")}


def check_links(root):
    errors, checked = [], 0
    documents = maintained_documents(root)
    for document in documents:
        # External URLs are not fetched.
        for value, target, fragment in relative_links(document):
            checked += 1
            if not target.exists():
                errors.append(f"{document.relative_to(root)}: missing {value}")
            elif fragment and target.suffix == ".md" and unquote(fragment) not in anchors(target.read_text()):
                errors.append(f"{document.relative_to(root)}: missing heading {value}")
    current = {p.parent.name for p in root.glob("plugins/*/skills/*/SKILL.md")}
    retired = retired_names(root) - current
    # These nouns remain valid artifact or concept names after their former
    # skill was renamed or merged. Link resolution still catches stale paths.
    # "develop", "refine", "improve" and "harden" are also ordinary verbs, and
    # "design-system" is the common UI term for a component and token library.
    word_names = {"develop", "refine", "improve", "harden", "design-system"}
    ambiguous = {"runbook", "postmortem", "observability", "data-recovery", "dependencies", "production-readiness",
                 *word_names}
    for asset in sorted((root / "docs/images").glob("*.svg")):
        text = asset.read_text()
        for old in sorted(retired - ambiguous):
            if re.search(r"(?<![\w-])" + re.escape(old) + r"(?![\w-])", text, re.I):
                errors.append(f"{asset.relative_to(root)}: obsolete skill name {old}")

    for document in documents:
        if document.name == "maintainer-reference.md":
            continue
        # The changelog is history: its migration notes name what changed.
        if document == root / "CHANGELOG.md":
            continue
        body = prose(document.read_text())
        # External primary-source URLs may contain legacy names as URL path
        # segments (e.g. a provider's /backup-recovery/ page); these are not
        # references to the repository's skill inventory.
        prose_without_urls = re.sub(r"https?://[^\s)]+", "", body)
        # Retired names that are also ordinary words or other tools' terms (a git
        # branch, a strategy mode) are flagged only where they read as a skill: a
        # skill folder in a path, `name` beside skill/activity/method, a verb such
        # as "use `name`", or `name` offered as an alternative to another skill.
        for old in sorted(retired & word_names):
            q = r"`/?" + re.escape(old) + r"`"
            pattern = (r"skills/" + re.escape(old) + r"/|" + q + r"\s+(?:skill|activity|method)\b|"
                       r"\b(?:use|run|invoke|see|read|call)\s+(?:the\s+)?" + q + r"|" + q + r"\s+or\s+`")
            if re.search(pattern, prose_without_urls, re.I):
                errors.append(f"{document.relative_to(root)}: obsolete skill name {old}")
        for old in sorted(retired - ambiguous):
            # Catch skill identities in prose as well as backticks. The retired-names
            # list is the authority; ordinary words like "interaction design"
            # are not themselves obsolete names.
            if re.search(r"(?<![\w-])" + re.escape(old) + r"(?![\w-])", prose_without_urls, re.I):
                errors.append(f"{document.relative_to(root)}: obsolete skill name {old}")

        # A link may resolve even when its displayed label advertises a retired
        # skill, e.g. [Interaction design](.../interface-design/SKILL.md).
        for label, value in re.findall(r"\[([^]\n]+)\]\(([^\s)]+)(?:\s+[^)]*)?\)", body):
            link = urlsplit(value.strip("<>"))
            if link.scheme or link.netloc:
                continue
            target = (document.parent / unquote(link.path)).resolve() if link.path else document
            label_name = re.sub(r"\s+", "-", label.strip(" \t\n`*").lower())
            if (label_name in (retired - ambiguous) and target.name == "SKILL.md"
                    and target.parent.name != label_name):
                errors.append(f"{document.relative_to(root)}: obsolete skill link label {label}")
    return errors, checked



def check_source_catalogue(root):
    """Keep the maintained ownership table aligned with real packaged skills."""
    document = root / "docs/maintainers/sources.md"
    if not document.exists():
        return []
    body = document.read_text()
    errors = []
    upstream = load_sources(root, verify=False)
    managed = {Path(source["destination"]) for source in upstream}
    local = {(path.parent.name, "Local", path.parents[2].name)
             for path in root.glob("plugins/*/skills/*/SKILL.md")
             if path.parent.relative_to(root) not in managed}
    expected = local | {(Path(source["destination"]).name, "Upstream", source["plugin"])
                        for source in upstream}
    owners = {path.parent.name for path in root.glob("plugins/*/plugin.json")}

    if "| Skill | Origin | Plugin |" not in body or "</details>" not in body:
        return ["source catalogue: missing skill table"]
    skill_section = body.split("| Skill | Origin | Plugin |", 1)[1].split("</details>", 1)[0]
    listed = []
    for line in skill_section.splitlines():
        if not line.startswith("|") or line.startswith("| ---"):
            continue
        match = re.fullmatch(r"\| \[([^]]+)\]\([^)]+\) \| (Local|Upstream) \| `([^\`]+)` \|", line)
        if not match:
            errors.append(f"source catalogue: malformed skill row {line[:120]}")
        else:
            listed.append(match.groups())
    if len(listed) != len(set(listed)):
        errors.append("source catalogue: duplicate skill rows")
    if set(listed) != expected:
        errors.append(f"source catalogue: skills missing={sorted(expected-set(listed))}; extra={sorted(set(listed)-expected)}")

    marker = "| Plugin | Applicability | Skills | Responsibility |"
    if marker not in body or "### Setup, repository and delivery ownership" not in body:
        return errors + ["source catalogue: missing package table"]
    package_section = body.split(marker, 1)[1].split("### Setup, repository and delivery ownership", 1)[0]
    packages = {}
    for line in package_section.splitlines():
        if not line.startswith("|") or line.startswith("| ---"):
            continue
        match = re.fullmatch(r"\| `([^\`]+)` \| (Generic(?: support)?|Technical) \| (\d+) \| .* \|", line)
        if not match:
            errors.append(f"source catalogue: malformed package row {line[:120]}")
            continue
        name, category, count = match.groups()
        if name in packages:
            errors.append(f"source catalogue: duplicate package {name}")
        packages[name] = int(count)
    if set(packages) != owners:
        errors.append(f"source catalogue: packages missing={sorted(owners-set(packages))}; extra={sorted(set(packages)-owners)}")
    actual_counts = Counter(owner for _, _, owner in expected)
    for package, count in packages.items():
        if count != actual_counts[package]:
            errors.append(f"source catalogue: {package} declares {count} skills, has {actual_counts[package]}")

    totals = re.search(r"The collection has (\d+) independent packages and (\d+) skills: (\d+) local and (\d+) acquired\.", body)
    breakdown = Counter(origin for _, origin, _ in expected)
    real = (len(owners), len(expected), breakdown["Local"], breakdown["Upstream"])
    if not totals or tuple(map(int, totals.groups())) != real:
        errors.append(f"source catalogue: incorrect inventory totals; expected {real}")
    caption = re.search(r"<summary>All (\d+) skills and their current owners</summary>", body)
    if not caption or int(caption.group(1)) != len(expected):
        errors.append(f"source catalogue: incorrect skill catalogue heading; expected {len(expected)}")
    return errors


def check_package_links(package, local_names, notices):
    """Check owned Markdown resource closure without interpreting upstream examples as files."""
    errors, checked, seen = [], 0, set()
    package = package.resolve()
    queue = [*package.glob("*.md"), *(package / "skills" / n / "SKILL.md" for n in local_names)]
    framing = {
        "workflow-framing": ["../system/SKILL.md"],
        "composition-framing": ["../../README.md"],
        "frontend-framing": ["../frontend-conventions/SKILL.md"],
        "backend-framing": ["../backend-conventions/SKILL.md"],
        "ai-framing": ["../ai-conventions/SKILL.md"],
        "implementation-entrypoint": ["../system/SKILL.md", "../git-contributions/SKILL.md", "../test/SKILL.md"],
    }
    for notice in notices:
        skill = package / "skills" / notice["installed_skill"]
        for adaptation in notice.get("adaptations", []):
            for resource in framing.get(adaptation, []):
                target = (skill / resource).resolve()
                checked += 1
                if not target.is_relative_to(package) or not target.is_file():
                    errors.append(f"{package.name}: missing/escaping adaptation resource {skill.name}/{resource}")
    while queue:
        document = queue.pop()
        if document in seen or not document.is_file():
            continue
        seen.add(document)
        for value, target, fragment in relative_links(document):
            checked += 1
            if not target.is_relative_to(package):
                errors.append(f"{package.name}: resource escapes package: {document.relative_to(package)} -> {value}")
            elif not target.exists():
                errors.append(f"{package.name}: missing resource: {document.relative_to(package)} -> {value}")
            elif target.suffix == ".md":
                if fragment and unquote(fragment) not in anchors(target.read_text()):
                    errors.append(f"{package.name}: missing resource heading: {document.relative_to(package)} -> {value}")
                queue.append(target)
    return errors, checked


# The plugin itself, named in the bootstrap text like a skill.
BOOTSTRAP_WORDS = {"sdlc"}


def check_bootstrap(root):
    """Skill names in the session bootstrap must exist: each session loads skills by them."""
    path = root / "plugins/sdlc/hooks/session-bootstrap.md"
    if not path.is_file():
        return []
    skills = {p.parent.name for p in root.glob("plugins/sdlc/skills/*/SKILL.md")}
    named = set(re.findall(r"`/?(?:sdlc:)?([a-z][a-z-]*)`", path.read_text()))
    return [f"{path.relative_to(root)}: names unknown skill {name}" for name in sorted(named - skills - BOOTSTRAP_WORDS)]


def check_built(root, built, selected=None):
    errors = []
    packages = {p.name for p in (root / "plugins").iterdir() if (p / "plugin.json").exists()}
    if selected is not None:
        unknown = set(selected) - packages
        if unknown:
            errors.append(f"Unknown selected plugins: {sorted(unknown)}")
        packages = set(selected)
    actual = {p.name for p in built.iterdir() if p.is_dir()}
    if actual != packages:
        errors.append(f"Built plugins differ: missing={sorted(packages-actual)}, extra={sorted(actual-packages)}")
    sources = load_sources(root, selected)
    names = []
    for plugin in sorted(packages & actual):
        source, target = root / "plugins" / plugin, built / plugin
        managed = {root / s['destination'] for s in sources if s['plugin'] == plugin}
        expected_files = set(GENERATED_FILES)
        for path in source.rglob("*"):
            if any(path.is_relative_to(directory) for directory in managed):
                continue
            if not path.is_file() or "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}:
                continue
            expected_files.add(path.relative_to(source))
            copy = target / path.relative_to(source)
            if path.name == "plugin.json":
                expected = json.loads(path.read_text())
                if any(s["plugin"] == plugin for s in sources):
                    expected["license"] = "LicenseRef-Mixed"
                if not copy.exists() or json.loads(copy.read_text()) != expected:
                    errors.append(f"{plugin}: changed/missing plugin manifest")
            elif not copy.exists() or copy.read_bytes() != path.read_bytes():
                errors.append(f"{plugin}: changed/missing local resource {path.relative_to(source)}")
        # Files inside acquired skills are compared with the snapshot below.
        acquired_folders = {directory.relative_to(source) for directory in managed}
        for path in sorted(p.relative_to(target) for p in target.rglob("*") if p.is_file()):
            if path not in expected_files and not any(path.is_relative_to(a) for a in acquired_folders):
                errors.append(f"{plugin}: unexpected file {path}")
        for nested in target.rglob(".claude-plugin"):
            if nested.parent != target:
                errors.append(f"{plugin}: nested plugin manifest directory {nested.relative_to(target)}")
        root_manifest = target / "plugin.json"
        manifest = json.loads(root_manifest.read_text()) if root_manifest.is_file() else None
        for name, derive in ((".claude-plugin/plugin.json", claude_manifest),
                             (".cursor-plugin/plugin.json", lambda m: cursor_manifest(m, target))):
            client = target / name
            if manifest is None or not client.is_file():
                errors.append(f"{plugin}: missing {name}")
            elif json.loads(client.read_text()) != derive(manifest):
                errors.append(f"{plugin}: {name} differs from plugin.json")
        notice_path = target / "UPSTREAM-NOTICES.json"
        if not notice_path.exists():
            errors.append(f"{plugin}: missing upstream notices")
            continue
        notices = json.loads(notice_path.read_text())
        expected_sources = [s for s in sources if s["plugin"] == plugin]
        recorded_sources = [{k: v for k, v in n.items() if k != "installed_skill"} for n in notices]
        if Counter(map(lambda s: json.dumps(s, sort_keys=True), expected_sources)) != Counter(map(lambda s: json.dumps(s, sort_keys=True), recorded_sources)):
            errors.append(f"{plugin}: notices differ from lockfile")
        local = {p.parent.name for p in source.glob("skills/*/SKILL.md") if p.parent not in managed}
        upstream = {n["installed_skill"] for n in notices}
        expected_names = local | upstream
        actual_names = {p.name for p in (target / "skills").iterdir() if p.is_dir()}
        if expected_names != actual_names or local & upstream or len(upstream) != len(notices):
            errors.append(f"{plugin}: skill inventory differs or collides")
        expected_notices = [dict(s, installed_skill=Path(s['destination']).name) for s in expected_sources]
        for notice in notices:
            if notice not in expected_notices:
                errors.append(f'{plugin}: invalid acquired skill notice')
                continue
            # Reconstruct only consumer adaptations, checking all acquired resources against committed bytes.
            import shutil
            import tempfile
            with tempfile.TemporaryDirectory() as tmp:
                expected = Path(tmp) / notice['installed_skill']
                shutil.copytree(root / notice['destination'], expected)
                adapt_skill(expected, notice)
                actual_skill = target / 'skills' / notice['installed_skill']
                expected_files = {p.relative_to(expected) for p in expected.rglob('*') if p.is_file()}
                actual_files = {p.relative_to(actual_skill) for p in actual_skill.rglob('*') if p.is_file()} - {Path('UPSTREAM.json')}
                if expected_files != actual_files or any(not (actual_skill / p).is_file() or (expected / p).read_bytes() != (actual_skill / p).read_bytes() for p in expected_files):
                    errors.append(f'{plugin}: acquired resources differ: {notice["installed_skill"]}')
            skill = target / "skills" / notice["installed_skill"]
            record = skill / "UPSTREAM.json"
            if not (skill / "SKILL.md").exists() or not record.exists() or json.loads(record.read_text()) != notice:
                errors.append(f"{plugin}: incomplete upstream skill {skill.name}")
            if notice["license_path"] and not (skill / "UPSTREAM-LICENSE.txt").is_file():
                errors.append(f"{plugin}: missing upstream license {skill.name}")
        package_errors, _ = check_package_links(target, local, notices)
        errors.extend(package_errors)
        names.extend(actual_names)
    duplicates = [name for name, count in Counter(names).items() if count > 1]
    if duplicates:
        errors.append(f"Duplicate installed skill names: {sorted(duplicates)}")
    return errors, len(names)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--built", type=Path, help="Fresh build to check against source; all plugins unless --plugin is supplied")
    parser.add_argument("--plugin", action="append", help="Expected plugin in a selected build; repeatable, requires --built")
    args = parser.parse_args()
    if args.plugin and not args.built:
        parser.error('--plugin requires --built')
    errors, count = check_links(ROOT)
    errors.extend(check_source_catalogue(ROOT))
    errors.extend(check_svg_xml(ROOT))
    errors.extend(check_bootstrap(ROOT))
    print(f"Checked {count} maintained relative links/anchors, migration names and source catalogue")
    if args.built:
        build_errors, skills = check_built(ROOT, args.built.resolve(), args.plugin)
        errors.extend(build_errors)
        print(f"Checked built inventory, local resources and package closure: {skills} skills")
    if errors:
        raise SystemExit("\n".join(errors))


if __name__ == "__main__":
    main()
