"""Validate the declared relationships between skills.

Three checks, all decidable from the files:

- routers: explicit-only, user-invocable, targets exist, targets are model-invoked,
  and no router points at another router;
- composition: `## Composition` holds only typed cross-plugin connections in the
  fixed wording and ends with the fallback; a skill relying on installed expertise
  has the section; no local skill names or links another plugin's skill or plugin;
- handoff coverage: every lifecycle phase has a row in the phase handoff matrix,
  and every label in that matrix resolves to a work state or a declared wildcard.
"""
import json
import re
from pathlib import Path

import yaml

try:
    from skill_schema import SDLC_PHASES
except ModuleNotFoundError:
    from scripts.skill_schema import SDLC_PHASES

ROUTER_CALL = re.compile(r"Call the Skill tool[^\n]*")
QUOTED = re.compile(r'"([A-Za-z0-9][A-Za-z0-9-]*)"')
BACKTICK_NAME = re.compile(r"`([a-z][a-z0-9]*(?:-[a-z0-9]+)*)`")
SKILL_LINK = re.compile(r"\]\(([^)\s]+)")

# The six cross-plugin connection types and their fixed wording (docs/concepts.md#connections).
CONNECTION_TYPES = (
    "Stack", "Discipline", "Business and product", "Communication",
    "Operations platform", "Security and privacy",
)
_TYPES = "|".join(re.escape(kind) for kind in CONNECTION_TYPES)
CONNECTION_LINE = re.compile(r"^- \*\*(" + _TYPES + r")\.\*\* ")
CONNECTION_WORDING = re.compile(
    r"^- \*\*(?:" + _TYPES + r")\.\*\* For .+, use installed .+ when (?:it is|they are) available\.$"
)
FALLBACK = re.compile(
    r"Without installed expertise, use project evidence and primary sources, "
    r"and keep the (?:calling )?activity's outcome, acceptance and stopping point\."
)
# Sentences that rely on outside expertise; a skill using them needs `## Composition`.
OUTSIDE_EXPERTISE = re.compile(
    r"installed [A-Za-z ,/()-]{0,80}?(?:expertise|guidance|specialist)|affected stack",
    re.IGNORECASE,
)

WORK_ORDER = [
    "planning", "requirements", "design", "implementation",
    "testing", "deployment", "maintenance", "incident", "postmortem",
]

# Matrix label -> work state. Compound cells are split on "/".
WORK_LABELS = {
    "planning": "planning",
    "intake": "planning",
    "product definition": "planning",
    "project planning": "planning",
    "requirements": "requirements",
    "requirements analysis": "requirements",
    "design": "design",
    "design validation": "design",
    "implementation preparation": "implementation",
    "implementation": "implementation",
    "testing": "testing",
    "verification and review": "testing",
    "review": "implementation",
    "deployment": "deployment",
    "release": "deployment",
    "maintenance": "maintenance",
    "operations": "maintenance",
    "operate": "maintenance",
    "incident": "incident",
    "incident / learning": "incident",
    "postmortem": "postmortem",
}

# Labels that are deliberately not a work state: a wildcard boundary.
WORK_WILDCARDS = {"any reopen", "earlier phase"}


def line_of(text, position):
    return text[:position].count("\n") + 1


def load_skills(root):
    skills = {}
    for path in sorted((root / "plugins").glob("*/skills/*/SKILL.md")):
        text = path.read_text()
        parts = text.split("---", 2)
        body = parts[2] if len(parts) == 3 else ""
        frontmatter = {}
        error = None
        if len(parts) == 3:
            try:
                frontmatter = yaml.safe_load(parts[1]) or {}
            except yaml.YAMLError as problem:
                error = f"{path.relative_to(root)}: invalid frontmatter ({problem})"
        if not isinstance(frontmatter, dict):
            error = error or f"{path.relative_to(root)}: frontmatter is not a mapping"
            frontmatter = {}
        skills[path.parent.name] = {
            "path": path,
            "package": path.relative_to(root).parts[1],
            "frontmatter": frontmatter,
            "body": body,
            "error": error,
        }
    return skills


def router_targets(body):
    """Return every skill named after "Call the Skill tool" in the body."""
    targets = []
    for match in ROUTER_CALL.finditer(body):
        for target in QUOTED.findall(match.group(0)):
            if target not in targets:
                targets.append(target)
    return targets


def composition_section(body):
    """Return the text under `## Composition`, or an empty string."""
    lines = body.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip() == "## Composition":
            start = index + 1
            break
    if start is None:
        return ""
    collected = []
    for line in lines[start:]:
        if re.match(r"^##\s", line):
            break
        collected.append(line)
    return "\n".join(collected)


def composition_names(body):
    return BACKTICK_NAME.findall(composition_section(body))


def skill_links(text, base, known):
    """Resolve relative SKILL.md links to skill ids, excluding self-links."""
    found = []
    for match in SKILL_LINK.finditer(text):
        link = match.group(1).split("#")[0].strip("<>")
        if not link or link.startswith(("http", "mailto", "file:")):
            continue
        target = (base / link).resolve()
        if target.name == "SKILL.md" and target.parent.name in known:
            if target.parent.name != base.name:
                found.append((target.parent.name, line_of(text, match.start())))
    return found


def work_targets(label):
    """Resolve a handoff matrix label, including compound "a / b" cells."""
    normalized = label.strip().lower().strip("`")
    if normalized in WORK_LABELS:
        return [WORK_LABELS[normalized]]
    targets = []
    for part in normalized.split("/"):
        target = WORK_LABELS.get(part.strip())
        if target and target not in targets:
            targets.append(target)
    return targets


def is_explicit_only(skill):
    return skill["frontmatter"].get("disable-model-invocation") is True


def is_user_invocable(skill):
    return skill["frontmatter"].get("user-invocable", True) is not False


def validate_routers(root, skills):
    failures = [skill["error"] for skill in skills.values() if skill["error"]]
    routers = {name for name, skill in skills.items() if router_targets(skill["body"])}
    for name in sorted(routers):
        skill = skills[name]
        path = skill["path"].relative_to(root)
        if not is_explicit_only(skill):
            failures.append(f"{path}: router {name} must set disable-model-invocation: true")
        if not is_user_invocable(skill):
            failures.append(f"{path}: router {name} must stay user-invocable")
        for target in router_targets(skill["body"]):
            if target == name:
                failures.append(f"{path}: router {name} targets itself")
            elif target not in skills:
                failures.append(f"{path}: router {name} targets unknown skill {target}")
            else:
                if is_explicit_only(skills[target]):
                    failures.append(f"{path}: router {name} targets explicit-only skill {target}")
                if target in routers:
                    failures.append(f"{path}: router {name} chains to router {target}")
    return failures


def managed_skills(root):
    """Return the folder names of acquired upstream skills; their files are never edited."""
    path = root / "agent-depot.json"
    if not path.exists():
        return set()
    artifacts = json.loads(path.read_text()).get("artifacts", {})
    return {
        Path(artifact["destination"]).name
        for artifact in artifacts.values()
        if "/skills/" in (artifact.get("destination") or "")
    }


def composition_connections(body):
    """Return the connection types declared under `## Composition`, in order."""
    found = []
    for line in composition_section(body).splitlines():
        match = CONNECTION_LINE.match(line.strip())
        if match and match.group(1) not in found:
            found.append(match.group(1))
    return found


def body_outside_composition(body):
    section = composition_section(body)
    return body.replace(section, "") if section else body


def relies_on_outside_expertise(body):
    """Detect a connecting sentence; code, quoted examples and the fallback are not reliance."""
    text = re.sub(r"```.*?```", "", body, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"\"[^\"\n]*\"", "", text)
    text = text.replace("Without installed expertise", "")
    return bool(OUTSIDE_EXPERTISE.search(text))


def validate_compositions(root, skills, managed=None):
    """`## Composition` holds only typed cross-plugin connections and ends with the fallback.

    A skill that relies on outside expertise elsewhere in its body must have the section.
    """
    managed = managed_skills(root) if managed is None else managed
    failures = []
    for name in sorted(skills):
        if name in managed:
            continue
        skill = skills[name]
        path = skill["path"].relative_to(root)
        section = composition_section(skill["body"])
        if not section.strip():
            if relies_on_outside_expertise(skill["body"]):
                failures.append(
                    f"{path}: relies on installed expertise without a ## Composition section"
                )
            continue
        lines = [line.strip() for line in section.splitlines() if line.strip()]
        if not FALLBACK.fullmatch(lines[-1]):
            failures.append(f"{path}: ## Composition must end with the standard fallback sentence")
            lines = lines + [""]
        if len(lines) < 2:
            failures.append(f"{path}: ## Composition declares no connection")
        for line in lines[:-1]:
            match = CONNECTION_LINE.match(line)
            if not match:
                failures.append(
                    f"{path}: ## Composition line is not a typed connection: {line[:60]!r}"
                )
            elif not CONNECTION_WORDING.match(line):
                failures.append(
                    f"{path}: {match.group(1)} connection must read "
                    "'For <need>, use installed <capability> expertise when it is available.'"
                )
        for target in BACKTICK_NAME.findall(section):
            if target in skills and target != name:
                failures.append(
                    f"{path}: composition names skill {target}; "
                    "describe the capability, or link a same-plugin skill at its point of use"
                )
        for target, _ in skill_links(section, skill["path"].parent, set(skills)):
            failures.append(
                f"{path}: composition links skill {target}; "
                "describe the capability, or link a same-plugin skill at its point of use"
            )
    return failures


def skill_documents(skill):
    """The authored Markdown of a skill: SKILL.md and its references."""
    folder = skill["path"].parent
    return [skill["path"]] + sorted(
        path for path in folder.rglob("*.md") if path.name != "SKILL.md"
    )


def validate_cross_package_names(root, skills, managed=None):
    """A local skill never names or links a skill or plugin of another package."""
    managed = managed_skills(root) if managed is None else managed
    plugins = {path.name for path in (root / "plugins").glob("*") if path.is_dir()}
    plugins_root = (root / "plugins").resolve()
    failures = []
    for name in sorted(skills):
        if name in managed:
            continue
        skill = skills[name]
        package = skill["package"]
        for document in skill_documents(skill):
            relative = document.relative_to(root)
            for number, line in enumerate(document.read_text().splitlines(), 1):
                for target in BACKTICK_NAME.findall(line):
                    if "-" not in target:
                        continue
                    if target in skills and skills[target]["package"] != package:
                        failures.append(
                            f"{relative}:{number}: names {target} from plugin "
                            f"{skills[target]['package']}; describe the capability instead"
                        )
                    elif target in plugins and target != package and target not in skills:
                        failures.append(
                            f"{relative}:{number}: names plugin {target}; describe the capability instead"
                        )
                for match in SKILL_LINK.finditer(line):
                    link = match.group(1).split("#")[0].strip("<>")
                    if not link or link.startswith(("http", "mailto", "file:")):
                        continue
                    target = (document.parent / link).resolve()
                    if not target.is_relative_to(plugins_root):
                        continue
                    other = target.relative_to(plugins_root).parts[0]
                    if other != package:
                        failures.append(
                            f"{relative}:{number}: links into plugin {other}; describe the capability instead"
                        )
    return failures


def handoff_rows(root):
    """Return (from, to, line) for each row of the phase handoff matrix."""
    path = root / "plugins/sdlc/skills/system/references/handoff.md"
    if not path.exists():
        return []
    rows = []
    in_matrix = False
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if line.startswith("## "):
            in_matrix = line.strip() == "## Phase handoff matrix"
            continue
        if not in_matrix or not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2 or cells[0] == "From" or set(cells[0]) <= {"-", ":"}:
            continue
        rows.append((cells[0], cells[1], number))
    return rows


def validate_handoff_coverage(root):
    package = root / "plugins/sdlc/skills/system"
    if not package.exists():
        # A synthetic package fixture has no lifecycle; the real collection does.
        return []
    path = package / "references/handoff.md"
    if not path.exists():
        return [f"missing handoff matrix: {path.relative_to(root)}"]
    rows = handoff_rows(root)
    if not rows:
        return ["handoff matrix not found or empty"]
    failures = []
    reached = set()
    for source_label, target_label, number in rows:
        source = work_targets(source_label)
        target = work_targets(target_label)
        if not source and source_label.strip().lower() not in WORK_WILDCARDS:
            failures.append(
                f"handoff row {number}: {source_label!r} is not a work state or wildcard"
            )
        if not target and target_label.strip().lower() not in WORK_WILDCARDS:
            failures.append(
                f"handoff row {number}: {target_label!r} is not a work state or wildcard"
            )
        reached.update(source)
    for phase in sorted(SDLC_PHASES):
        if phase not in reached:
            failures.append(f"phase {phase} has no row in the phase handoff matrix")
    return failures


GLANCE_ITEMS = ("First", "Produces", "Stops at", "Next")
WORK_TYPES = Path("plugins/sdlc/skills/system/references/work-types.json")


def glance_section(body):
    """Return the text of `## At a glance` when it is the body's first section, else None."""
    heads = [m for m in re.finditer(r"^## .*$", body, re.M)]
    if not heads or heads[0].group(0).strip() != "## At a glance":
        return None
    end = heads[1].start() if len(heads) > 1 else len(body)
    return body[heads[0].end():end]


def route_successors(root):
    """{activity: set of activities that follow it on some work-type route}.

    Light steps after a route's first step are checks the step before makes, so they
    are skipped. A milestone loop's last step continues with its first; a route's last
    step continues with the activity the route returns to.
    """
    path = root / WORK_TYPES
    if not path.exists():
        return {}
    found = {}

    def loaded(steps):
        return [s["activity"] for i, s in enumerate(steps) if i == 0 or s.get("depth") != "light"]

    def link(sequence):
        for a, b in zip(sequence, sequence[1:]):
            found.setdefault(a, set()).add(b)

    for work_type in json.loads(path.read_text())["work_types"]:
        sequence = []
        for item in work_type["route"]:
            if "for_each" in item:
                loop = loaded(item["steps"])
                sequence += loop
                link(loop + loop[:1])
            elif not sequence or item.get("depth") != "light":
                sequence.append(item["activity"])
        link(sequence)
        returns = work_type.get("returns_to") or {}
        if returns.get("activity") and sequence:
            found.setdefault(sequence[-1], set()).add(returns["activity"])
        if returns.get("ticket_route"):
            link(loaded(returns["ticket_route"]))
    return found


def validate_at_a_glance(root, skills, managed=None):
    """Every authored activity opens with `## At a glance`: First, Produces, Stops at, Next.

    For an activity on a work-type route, Next names every activity that follows it.
    """
    managed = managed_skills(root) if managed is None else managed
    successors = route_successors(root)
    data_path = root / WORK_TYPES
    stops = json.loads(data_path.read_text()).get("stops", {}) if data_path.exists() else {}
    failures = []
    for name in sorted(skills):
        skill = skills[name]
        metadata = skill["frontmatter"].get("metadata") or {}
        if name in managed or metadata.get("kind") != "activity":
            continue
        path = skill["path"].relative_to(root)
        section = glance_section(skill["body"])
        if section is None:
            failures.append(f"{path}: an activity's first section must be ## At a glance")
            continue
        items = re.findall(r"^- \*\*([^*]+?):\*\*", section, re.M)
        if tuple(items) != GLANCE_ITEMS:
            failures.append(f"{path}: ## At a glance must list {', '.join(GLANCE_ITEMS)} in order, found {items}")
            continue
        if skill["package"] != "sdlc":
            continue
        next_line = re.search(r"^- \*\*Next:\*\*(.*)$", section, re.M).group(1)
        # A successor is named as a skill to load ("the `test` skill", "`implement` or `fix` skill")
        # or as a command to suggest ("`/release`"), never as a bare verb.
        named = set(re.findall(r"`/([a-z0-9-]+)`", next_line))
        for group in re.findall(r"((?:`[a-z0-9-]+`(?:,| or| and)?\s*)+)(?:\]\([^)]*\)\s*)?skill", next_line):
            named |= set(re.findall(r"`([a-z0-9-]+)`", group))
        missing = sorted(successors.get(name, set()) - named)
        if missing:
            failures.append(f"{path}: ## At a glance Next must name route successors as skills to load: {', '.join(missing)}")
        kind = stops.get(name)
        stops_line = re.search(r"^- \*\*Stops at:\*\*(.*)$", section, re.M).group(1)
        if kind == "check" and "accepted only on" not in stops_line:
            failures.append(f"{path}: a check stop must say the result is accepted only on the user's answer")
        if kind == "continue" and "without asking" not in next_line:
            failures.append(f"{path}: a continue stop must hand off to the next skill without asking")
    return failures


def validate_relationships(root):
    skills = load_skills(root)
    return (
        validate_routers(root, skills)
        + validate_compositions(root, skills)
        + validate_cross_package_names(root, skills)
        + validate_handoff_coverage(root)
        + validate_at_a_glance(root, skills)
    )
