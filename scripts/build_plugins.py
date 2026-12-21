#!/usr/bin/env python3
"""Build self-contained portable plugins from committed upstream snapshots."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile

try:
    from upstream_sources import load_sources
    from skill_metadata import validate_skill_metadata
    from skill_schema import DOMAINS, INVOCATIONS, KINDS, ORIGINS, PACKS, PHASES, ROLES, SCOPES
except ModuleNotFoundError:
    from scripts.upstream_sources import load_sources
    from scripts.skill_metadata import validate_skill_metadata
    from scripts.skill_schema import DOMAINS, INVOCATIONS, KINDS, ORIGINS, PACKS, PHASES, ROLES, SCOPES

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PLUGINS = ('sdlc',)
# Fields Claude's plugin manifest defines; other clients keep reading the root plugin.json.
CLAUDE_MANIFEST_FIELDS = ('name', 'version', 'description', 'author', 'homepage', 'repository',
                          'license', 'keywords')


def claude_manifest(manifest):
    """Return the manifest Claude reads from .claude-plugin/plugin.json.

    claude.ai accepts a plugin only with its manifest there; Claude Code falls back to
    the marketplace entry without it. Collection-specific fields such as `extensions`
    are left out because Claude does not define them.
    """
    return {key: manifest[key] for key in CLAUDE_MANIFEST_FIELDS if key in manifest}


def cursor_manifest(manifest, package):
    """Return the manifest Cursor reads from .cursor-plugin/plugin.json.

    It names the skills folder and, when the package ships one, the hook file
    (hooks/hooks-cursor.json runs the same session-start script as Claude Code).
    """
    result = {key: manifest[key] for key in ('name', 'version', 'description') if key in manifest}
    result['skills'] = './skills/'
    if (package / 'hooks/hooks-cursor.json').is_file():
        result['hooks'] = './hooks/hooks-cursor.json'
    return result


def select_plugins(root, requested=None, all_plugins=False):
    available = {p.parent.name for p in (root / 'plugins').glob('*/plugin.json')}
    if all_plugins and requested:
        raise ValueError('--all and --plugin cannot be combined')
    selected = sorted(available) if all_plugins else list(dict.fromkeys(requested or DEFAULT_PLUGINS))
    if not selected or set(selected) - available:
        raise ValueError('Unknown plugin selection: ' + ', '.join(sorted(set(selected) - available)))
    return selected



def adapt_skill(target, source):
    adaptations = source.get('adaptations', [])
    if not adaptations:
        return
    if set(adaptations) - {'nested-plugin-manifests', 'workflow-framing', 'composition-framing', 'instruction-authoring-framing', 'documentation-paths', 'string-metadata', 'inline-adversarial-review', 'frontend-framing', 'backend-framing', 'ai-framing', 'usage-labels', 'support-visibility', 'implementation-entrypoint'}:
        raise ValueError('Unknown upstream adaptation')
    if 'nested-plugin-manifests' in adaptations:
        # An upstream repository's own plugin packaging, not skill content. claude.ai
        # skips a plugin that contains a nested .claude-plugin/plugin.json.
        nested = [path for path in target.rglob('.claude-plugin') if path.is_dir()]
        if not nested:
            raise ValueError('nested-plugin-manifests declared without a nested .claude-plugin')
        for path in nested:
            shutil.rmtree(path)
    for document in target.rglob('*.md'):
        text = document.read_text()
        if 'documentation-paths' in adaptations:
            text = text.replace('docs/agents/', 'documentation/engineering/').replace('docs/adr/', 'documentation/decisions/adr/')
        if document.name == 'SKILL.md' and document.parent == target:
            if 'support-visibility' in adaptations or 'implementation-entrypoint' in adaptations:
                import yaml
                parts = text.split('---', 2)
                metadata = yaml.safe_load(parts[1])
                if 'support-visibility' in adaptations:
                    # Preserve explicit upstream controls, including an explicit true.
                    metadata.setdefault('user-invocable', False)
                if 'implementation-entrypoint' in adaptations:
                    if metadata.get('name') != 'implement':
                        raise ValueError('Implementation framing requires implement')
                    metadata.setdefault('user-invocable', True)
                    metadata['description'] = 'Implement agreed work from a conversation, local spec or optional tracker, with repository conventions, design readiness, verification and contribution flow.'
                    parts[2] = '\n\nRead [system](../system/SKILL.md) for scope, stopping points, unattended blockers, design readiness and artifact homes. Use the agreed request without requiring tickets; commit to the objective\'s feature branch, preserving unrelated work. Significant UI interactions and backend behavior contracts must be established before implementation. Read [Git contributions](../git-contributions/SKILL.md) for the objective worktree and [verification](../test/SKILL.md) for scenario-led verification after meaningful increments: run affected checks/journeys, inspect telemetry/state, repair and recheck without weakening acceptance.\n' + parts[2]
                text = '---\n' + yaml.safe_dump(metadata, sort_keys=False, allow_unicode=True) + '---' + parts[2]
            if 'usage-labels' in adaptations:
                import yaml
                parts = text.split('---', 2)
                metadata = yaml.safe_load(parts[1])
                labels = source['labels']
                if labels.get('scope') not in SCOPES or labels.get('invocation') not in INVOCATIONS or labels.get('kind') not in KINDS or labels.get('origin') not in ORIGINS or labels.get('pack') not in PACKS or labels.get('phase') not in PHASES or labels.get('domain') not in DOMAINS or labels.get('role') not in ROLES or any(not isinstance(value, str) for value in labels.values()):
                    raise ValueError('Invalid usage labels')
                metadata.setdefault('metadata', {}).update(labels)
                text = '---\n' + yaml.safe_dump(metadata, sort_keys=False, allow_unicode=True) + '---' + parts[2]
            if 'string-metadata' in adaptations:
                import yaml
                parts = text.split('---', 2)
                metadata = yaml.safe_load(parts[1])
                metadata['metadata'] = {
                    key: value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
                    for key, value in metadata.get('metadata', {}).items()
                }
                text = '---\n' + yaml.safe_dump(metadata, sort_keys=False, allow_unicode=True) + '---' + parts[2]
            if 'inline-adversarial-review' in adaptations:
                import re
                text = text.replace(
                    '│  └─ Or delegate to: differential-review:adversarial-modeler agent\n'
                    '│     (Autonomous attacker modeling with concrete exploit scenarios)\n', '')
                text, count = re.subn(
                    r'## Agents\n.*?(?=\n---\n)',
                    '## Adversarial analysis\n\n'
                    'Use [the adversarial methodology](adversarial.md) directly for high-risk changes. '
                    'This portable bundle does not register a named subagent.\n', text, flags=re.DOTALL)
                if count != 1 or 'adversarial-modeler' in text:
                    raise ValueError('Unexpected differential-review agent instructions')
        if document.name == 'SKILL.md' and document.parent == target and 'workflow-framing' in adaptations and 'implementation-entrypoint' not in adaptations:
            parts = text.split('---', 2)
            text = '---' + parts[1] + '---\n\nRead [system](../system/SKILL.md) before applying this skill.\n' + parts[2]
        if document.name == 'SKILL.md' and document.parent == target and 'composition-framing' in adaptations:
            parts = text.split('---', 2)
            text = '---' + parts[1] + '---\n\nRead [package guidance](../../README.md) for scope, optional expertise and fallback.\n' + parts[2]
        if document.name == 'SKILL.md' and document.parent == target and 'instruction-authoring-framing' in adaptations:
            parts = text.split('---', 2)
            text = '---' + parts[1] + '---\n\nApply this method to the actual repository and request. Preserve necessary project constraints when shortening instructions; size and formatting targets are editing heuristics. Sample commands and attribution blocks illustrate structure, not project policy. Follow the host\'s instruction hierarchy and retain applicable parent rules; narrower instructions override only their conflicting scoped details. Create compatibility files only when needed within scope, preserving existing files.\n' + parts[2]
        if document.name == 'SKILL.md' and document.parent == target and 'frontend-framing' in adaptations:
            parts = text.split('---', 2)
            text = '---' + parts[1] + '---\n\nRead [frontend conventions](../frontend-conventions/SKILL.md) for project defaults before applying this skill. The accepted design and installed framework/Tailwind versions take precedence; this is not authorization to migrate or redesign.\n' + parts[2]
        if document.name == 'SKILL.md' and document.parent == target and 'backend-framing' in adaptations:
            parts = text.split('---', 2)
            text = '---' + parts[1] + '---\n\nRead [backend conventions](../backend-conventions/SKILL.md) before applying this skill. Accepted project constraints take precedence over upstream tooling/language suggestions. Do not migrate existing tooling or servers unless requested.\n' + parts[2]
        if document.name == 'SKILL.md' and document.parent == target and 'ai-framing' in adaptations:
            parts = text.split('---', 2)
            text = '---' + parts[1] + '---\n\nRead [Python AI and MCP conventions](../ai-conventions/SKILL.md) before applying this skill. For new MCP servers prefer Python and standalone fastmcp (`from fastmcp import FastMCP`); adapt MCP SDK examples to the installed standalone API. MCP-only work needs protocol/authorization tests, not an LLM or model-quality evaluation. Preserve accepted project choices.\n' + parts[2]
        document.write_text(text)


def build(root, selected, destination):
    if destination.exists():
        raise ValueError('Destination must not exist; existing installations are never overwritten')
    selected = select_plugins(root, selected)
    sources = load_sources(root, selected)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        output = Path(temp) / 'output'
        output.mkdir()
        for name in selected:
            package = root / 'plugins' / name
            if not package.is_dir() or name != package.name or '/' in name or '..' in name:
                raise ValueError('Unknown plugin: ' + name)
            managed = [root / source['destination'] for source in sources]
            local_caches = shutil.ignore_patterns('__pycache__', '*.pyc', '*.pyo')
            def ignore(directory, entries):
                if any(Path(directory).is_relative_to(snapshot) for snapshot in managed):
                    return []
                return local_caches(directory, entries)
            shutil.copytree(package, output / name, ignore=ignore)
        acquired = []
        for source in sources:
            # The package copy already contains the verified, unmodified snapshot.
            target = output / source['destination'].removeprefix('plugins/')
            import yaml
            metadata = yaml.safe_load((target / 'SKILL.md').read_text().split('---', 2)[1])
            name = metadata['name']
            if name != target.name:
                raise ValueError('Managed skill folder/name mismatch: ' + name)
            if (target / 'UPSTREAM.json').exists():
                raise ValueError('Upstream reserves the generated provenance filename: ' + name)
            adapt_skill(target, source)
            notice = dict(source, installed_skill=name)
            (target / 'UPSTREAM.json').write_text(json.dumps(notice, indent=2) + '\n')
            if source['license_path']:
                if not (target / 'UPSTREAM-LICENSE.txt').is_file():
                    raise ValueError('Missing committed upstream license: ' + name)
            elif not metadata.get('license'):
                raise ValueError('Missing upstream license declaration')
            acquired.append(notice)
        for name in selected:
            package = output / name
            notices = [s for s in acquired if s['plugin'] == name]
            (package / 'UPSTREAM-NOTICES.json').write_text(json.dumps(notices, indent=2) + '\n')
            # Root license covers local files only, never third-party directories.
            if notices:
                manifest = json.loads((package / 'plugin.json').read_text())
                manifest['license'] = 'LicenseRef-Mixed'
                (package / 'plugin.json').write_text(json.dumps(manifest, indent=2) + '\n')
            if (package / '.claude-plugin').exists():
                raise ValueError('Package reserves the generated .claude-plugin directory: ' + name)
            (package / '.claude-plugin').mkdir()
            manifest = json.loads((package / 'plugin.json').read_text())
            (package / '.claude-plugin/plugin.json').write_text(
                json.dumps(claude_manifest(manifest), indent=2, ensure_ascii=False) + '\n')
            if (package / '.cursor-plugin').exists():
                raise ValueError('Package reserves the generated .cursor-plugin directory: ' + name)
            (package / '.cursor-plugin').mkdir()
            (package / '.cursor-plugin/plugin.json').write_text(
                json.dumps(cursor_manifest(manifest, package), indent=2, ensure_ascii=False) + '\n')
        import jsonschema
        for package in output.iterdir():
            jsonschema.validate(json.loads((package / "plugin.json").read_text()),
                                json.loads((root / "schemas/plugin.schema.json").read_text()))
            for skill in package.glob("skills/*/SKILL.md"):
                validate_skill_metadata(skill)
        shutil.copytree(output, destination)
    return acquired


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--plugin', action='append', help='Plugin to bundle, repeatable; default: sdlc only')
    selection.add_argument('--all', action='store_true', help='Build every plugin discovered from its manifest')
    parser.add_argument('--destination', type=Path, required=True)
    args = parser.parse_args()
    selected = select_plugins(ROOT, args.plugin, args.all)
    acquired = build(ROOT, selected, args.destination.resolve())
    print(f'Built {len(selected)} plugins with {len(acquired)} upstream skills at {args.destination}')


if __name__ == '__main__':
    main()
