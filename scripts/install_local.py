#!/usr/bin/env python3
"""Build selected bundles into a new destination and print a client fragment.

This helper never edits a client configuration. It writes the build destination,
then prints the command or configuration fragment the chosen client expects.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PLUGIN = 'sdlc'


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--plugin',
        action='append',
        help='Plugin to build, repeatable; default: sdlc only',
    )
    parser.add_argument('--destination', type=Path, required=True, help='New build directory')
    parser.add_argument(
        '--client',
        choices=('claude', 'opencode', 'pi', 'vscode'),
        default='claude',
        help='Client fragment to print after the build',
    )
    return parser.parse_args()


def print_fragment(client, paths):
    if client == 'claude':
        print('\nLoad each complete bundle in Claude Code:')
        for path in paths:
            print(f'claude --plugin-dir "{path}"')
        print('\nRepeat --plugin-dir for additional bundles. Start a new session or run /reload-plugins.')
    elif client == 'opencode':
        print('\nMerge these absolute skill directories into the skills array in opencode.json or opencode.jsonc:')
        print(json.dumps({'$schema': 'https://opencode.ai/config.json', 'skills': [f'{path}/skills' for path in paths]}, indent=2))
    elif client == 'pi':
        print('\nMerge these absolute skill directories into the skills array in .pi/settings.json:')
        print(json.dumps({'skills': [f'{path}/skills' for path in paths]}, indent=2))
    elif client == 'vscode':
        print('\nMerge these complete plugin directories into your VS Code settings:')
        print(json.dumps({'chat.pluginLocations': {path: True for path in paths}}, indent=2))


def main():
    args = parse_args()
    plugins = list(dict.fromkeys(args.plugin or [DEFAULT_PLUGIN]))
    destination = args.destination.expanduser().resolve()

    if destination.exists():
        raise SystemExit(f'Destination already exists: {destination}\nChoose a new directory; the builder never overwrites a build.')

    command = [sys.executable, str(ROOT / 'scripts' / 'build_plugins.py')]
    for plugin in plugins:
        command.extend(['--plugin', plugin])
    command.extend(['--destination', str(destination)])

    print('Building: ' + ' '.join(command))
    result = subprocess.run(command, cwd=ROOT)
    if result.returncode != 0:
        return result.returncode

    paths = [str((destination / plugin).resolve()) for plugin in plugins]
    print(f'\nBuilt {len(paths)} bundle(s) at {destination}')
    print_fragment(args.client, paths)
    print('\nThis helper wrote only the build destination. It did not change any client configuration.')
    print('See docs/installation.md for updates, uninstall and the remaining client routes.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
