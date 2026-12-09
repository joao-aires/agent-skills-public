#!/usr/bin/env python3
"""Generate the documentation diagrams in docs/images/ from skill metadata.

    python scripts/diagrams/build.py            write every diagram
    python scripts/diagrams/build.py --check    fail if a committed diagram is stale
    python scripts/diagrams/build.py --preview DIR
                                                also write <name>-light.svg and <name>-dark.svg
                                                with a forced theme, for rendering checks

Skill names, kinds, phases, counts, artifact types and the role matrix are read
from the repository (see model.py); layout and prose labels live in figures.py.
"""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from figures import FIGURES, RETIRED  # noqa: E402
from model import ROOT, Model  # noqa: E402

OUTPUT = ROOT / 'docs/images'


def build(names=None, strict=True):
    """Return {name: Diagram}, raising when a label does not fit or names a retired skill."""
    model = Model()
    diagrams, errors = {}, []
    for name, figure in FIGURES.items():
        if names and name not in names:
            continue
        diagram = figure(model)
        errors += diagram.fit_errors
        match = RETIRED.search(diagram.render())
        if match:
            errors.append(f'{name}: retired name {match.group(0)!r}')
        diagrams[name] = diagram
    if errors and strict:
        raise SystemExit('\n'.join(errors))
    for error in errors:
        print('warning: ' + error, file=sys.stderr)
    return diagrams


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--check', action='store_true', help='fail if a committed diagram differs')
    parser.add_argument('--preview', type=Path, help='also write forced light and dark copies here')
    parser.add_argument('names', nargs='*', help='only these diagrams')
    args = parser.parse_args()
    diagrams = build(args.names, strict=not args.preview)
    if args.check:
        stale = [name for name, d in diagrams.items()
                 if not (OUTPUT / f'{name}.svg').exists() or (OUTPUT / f'{name}.svg').read_text() != d.render()]
        extra = [] if args.names else sorted(p.name for p in OUTPUT.glob('*.svg') if p.stem not in FIGURES)
        if stale:
            print('stale diagrams: ' + ', '.join(stale) + '; run python scripts/diagrams/build.py', file=sys.stderr)
        if extra:
            print('docs/images holds SVGs the builder does not make: ' + ', '.join(extra), file=sys.stderr)
        if stale or extra:
            return 1
        print(f'{len(diagrams)} diagrams are current')
        return 0
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, d in diagrams.items():
        (OUTPUT / f'{name}.svg').write_text(d.render())
        if args.preview:
            args.preview.mkdir(parents=True, exist_ok=True)
            for theme in ('light', 'dark'):
                (args.preview / f'{name}-{theme}.svg').write_text(d.render(theme))
    print(f'wrote {len(diagrams)} diagrams to {OUTPUT.relative_to(ROOT)}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
