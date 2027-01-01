#!/usr/bin/env python3
"""Write the plugin marketplace catalogs.

With --built, add Claude Code and Codex catalogs to a complete build output; the
publish workflow pushes that output to the distribution branch. With --repository,
write (or --check) the Claude Code catalog at the repository root. Its entries point
at the built bundles on the distribution branch, so `claude plugin marketplace add
<owner>/<repo>` works from the default branch without exposing unadapted sources.
"""
import argparse
import json
import sys
from pathlib import Path

try:
    from skill_metadata import display_name
except ModuleNotFoundError:
    from scripts.skill_metadata import display_name

COLLECTION = 'Conditor'
DESCRIPTION = 'Conditor: portable SDLC, strategy and operations skill bundles built from agent-skills-public.'
REPOSITORY_URL = 'https://github.com/joao-aires/agent-skills-public.git'
DISTRIBUTION_REF = 'claude-marketplace'
CATALOG = Path('.claude-plugin') / 'marketplace.json'


def labels(manifest):
    """Return the entry's `displayName`, which Claude Code shows in place of `name`."""
    return {'displayName': display_name(manifest)} if display_name(manifest) else {}


def write_marketplaces(destination, name, owner):
    targets = [destination / folder / 'marketplace.json'
               for folder in ('.claude-plugin', '.agents/plugins')]
    # Refuse before writing either catalog, including partial prior generations.
    for target in targets:
        if target.exists():
            raise FileExistsError(target)
    plugins = []
    for manifest_path in sorted(destination.glob('*/plugin.json')):
        manifest = json.loads(manifest_path.read_text())
        if manifest['name'] != manifest_path.parent.name:
            raise ValueError(f'Plugin name does not match its directory: {manifest_path}')
        plugins.append({
            'name': manifest['name'],
            **labels(manifest),
            'source': './' + manifest_path.parent.name,
            'description': manifest.get('description', ''),
            'version': manifest['version'],
        })
    if not plugins:
        raise ValueError('No built plugin manifests found')
    claude = {
        'name': name,
        'owner': {'name': owner},
        'description': DESCRIPTION,
        'plugins': plugins,
    }
    codex = {
        'name': name,
        'interface': {'displayName': COLLECTION},
        'plugins': [{
            'name': plugin['name'],
            'source': {'source': 'local', 'path': plugin['source']},
            'policy': {'installation': 'AVAILABLE', 'authentication': 'ON_INSTALL'},
            'category': 'Productivity',
        } for plugin in plugins],
    }
    for target, catalog in zip(targets, (claude, codex)):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + '\n')
    return len(plugins)


def repository_catalog(root, name, owner, url=REPOSITORY_URL, ref=DISTRIBUTION_REF):
    """Return the root Claude Code catalog for the source manifests under plugins/."""
    plugins = []
    for manifest_path in sorted((root / 'plugins').glob('*/plugin.json')):
        manifest = json.loads(manifest_path.read_text())
        if manifest['name'] != manifest_path.parent.name:
            raise ValueError(f'Plugin name does not match its directory: {manifest_path}')
        plugins.append({
            'name': manifest['name'],
            **labels(manifest),
            # Built bundles, not plugins/<name>: sources hold unadapted upstream snapshots.
            'source': {'source': 'git-subdir', 'url': url, 'path': manifest['name'], 'ref': ref},
            'description': manifest.get('description', ''),
            'version': manifest['version'],
        })
    if not plugins:
        raise ValueError('No plugin manifests found under plugins/')
    return {'name': name, 'owner': {'name': owner}, 'description': DESCRIPTION, 'plugins': plugins}


def render(catalog):
    return json.dumps(catalog, indent=2, ensure_ascii=False) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--built', type=Path, help='Output of build_plugins.py --all')
    mode.add_argument('--repository', type=Path, help='Repository root for the root Claude Code catalog')
    parser.add_argument('--check', action='store_true', help='With --repository, fail if the catalog is stale')
    parser.add_argument('--name', default='agent-skills-public')
    parser.add_argument('--owner', default='João Aires')
    parser.add_argument('--url', default=REPOSITORY_URL, help='With --repository, the Git URL that hosts the distribution branch')
    args = parser.parse_args()
    if args.built:
        if args.check:
            parser.error('--check applies to --repository')
        built = args.built.resolve()
        count = write_marketplaces(built, args.name, args.owner)
        print(f'Added Claude Code and Codex marketplace manifests for {count} plugins at {built}')
        return
    root = args.repository.resolve()
    expected = render(repository_catalog(root, args.name, args.owner, args.url))
    target = root / CATALOG
    if args.check:
        if not target.is_file() or target.read_text() != expected:
            sys.exit(f'{CATALOG} is stale; run: python scripts/build_plugin_marketplaces.py --repository .')
        print(f'{CATALOG} is current')
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(expected)
    print(f'Wrote {CATALOG} for {len(json.loads(expected)["plugins"])} plugins')


if __name__ == '__main__':
    main()
