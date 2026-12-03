#!/usr/bin/env python3
"""Report skill body sizes and gate local skills against the size baseline.

Acquired snapshots are immutable in this repository, so the gate reports them
separately and never treats them as regressions. Local guidance stays small
enough to load on selection; detail belongs in adjacent references.
"""
import argparse
import json
import math
from pathlib import Path
import sys

try:
    from upstream_sources import load_sources
except ModuleNotFoundError:
    from scripts.upstream_sources import load_sources

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BASELINE = ROOT / "tests/skill_size_baseline.json"
LINE_LIMIT = 200


def percentile(values, fraction):
    """Return the nearest-rank percentile of a small integer sample."""
    if not values:
        return 0
    ordered = sorted(values)
    return ordered[max(0, math.ceil(fraction * len(ordered)) - 1)]


def managed_destinations(root):
    """Read managed skill destinations without requiring a complete checkout."""
    if not (root / "agent-depot.json").is_file():
        return set()
    return {Path(source["destination"]).as_posix()
            for source in load_sources(root, verify=False)}


def measure(root, skill):
    body = skill.read_text()
    return {
        "path": skill.parent.relative_to(root).as_posix(),
        "lines": len(body.splitlines()),
        "bytes": len(body.encode()),
        "references": (skill.parent / "references").is_dir(),
    }


def discover(root):
    """Split measured skills into local guidance and immutable managed snapshots."""
    managed = managed_destinations(root)
    local, acquired = [], []
    for skill in sorted((root / "plugins").glob("*/skills/*/SKILL.md")):
        item = measure(root, skill)
        (acquired if item["path"] in managed else local).append(item)
    return local, acquired


def load_baseline(path):
    """Read the small allowlist of reviewed local exceptions."""
    value = json.loads(Path(path).read_text())
    if value.get("schemaVersion") != 1:
        raise ValueError("Expected skill size baseline schema version 1")
    exceptions = value.get("exceptions", {})
    if not isinstance(exceptions, dict):
        raise ValueError("Skill size baseline exceptions must be a mapping")
    for skill, entry in exceptions.items():
        if not isinstance(entry, dict) or not str(entry.get("reason", "")).strip():
            raise ValueError(f"Skill size baseline entry needs a reason: {skill}")
    return exceptions


def audit(root, baseline_path=None):
    """Measure the collection and return a report plus gate errors."""
    local, acquired = discover(root)
    exceptions = load_baseline(baseline_path) if baseline_path else {}
    over_local = [item for item in local if item["lines"] > LINE_LIMIT]
    over_acquired = [item for item in acquired if item["lines"] > LINE_LIMIT]
    errors = []
    for item in over_local:
        if item["path"] not in exceptions:
            errors.append(
                f"{item['path']}: {item['lines']} lines exceeds {LINE_LIMIT} "
                "and is not in the baseline"
            )
        if not item["references"]:
            errors.append(
                f"{item['path']}: {item['lines']} lines exceeds {LINE_LIMIT} "
                "without a references/ directory"
            )
    local_paths = {item["path"] for item in local}
    stale = sorted(set(exceptions) - local_paths)
    return {
        "local": local,
        "managed": acquired,
        "over_local": over_local,
        "over_managed": over_acquired,
        "exceptions": exceptions,
        "stale": stale,
        "errors": errors,
    }


def summary(items):
    lines = [item["lines"] for item in items]
    sizes = [item["bytes"] for item in items]
    return {
        "lines": (percentile(lines, 0.5), percentile(lines, 0.9), max(lines, default=0)),
        "bytes": (percentile(sizes, 0.5), percentile(sizes, 0.9), max(sizes, default=0)),
    }


def print_report(result):
    local, managed = result["local"], result["managed"]
    stats = summary(local)
    print(f"Local skills (body budget: {LINE_LIMIT} lines, {len(local)} skills)")
    print(f"  {'lines':>6} {'bytes':>8}  skill")
    for item in local:
        marker = "over" if item["lines"] > LINE_LIMIT else ""
        references = "references/" if item["references"] else "no references/"
        print(f"  {item['lines']:>6} {item['bytes']:>8}  {item['path']}  {references} {marker}".rstrip())
    print(f"  lines: median {stats['lines'][0]}, p90 {stats['lines'][1]}, max {stats['lines'][2]}")
    print(f"  bytes: median {stats['bytes'][0]}, p90 {stats['bytes'][1]}, max {stats['bytes'][2]}")

    print()
    print(f"Managed skills (immutable, excluded from the gate; {len(managed)} skills)")
    if result["over_managed"]:
        for item in result["over_managed"]:
            references = "references/" if item["references"] else "no references/"
            print(f"  {item['lines']:>6} {item['bytes']:>8}  {item['path']}  {references} over")
    else:
        print(f"  none over {LINE_LIMIT} lines")

    if result["exceptions"]:
        print()
        print("Reviewed local exceptions")
        for path, entry in sorted(result["exceptions"].items()):
            print(f"  {path}: {entry['reason']}")
    if result["stale"]:
        print()
        print("Baseline entries no longer matching a local skill: " + ", ".join(result["stale"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="fail on local budget regressions against the baseline")
    parser.add_argument("--baseline", type=Path, default=DEFAULT_BASELINE,
                        help="baseline allowlist (default: tests/skill_size_baseline.json)")
    parser.add_argument("--root", type=Path, default=ROOT,
                        help="repository checkout to measure (default: repository root)")
    args = parser.parse_args()

    baseline = args.baseline if args.baseline.exists() else None
    if args.check and baseline is None:
        print(f"Missing skill size baseline: {args.baseline}", file=sys.stderr)
        return 2
    try:
        result = audit(args.root.resolve(), baseline)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2

    print_report(result)
    if args.check:
        print()
        for error in result["errors"]:
            print(error, file=sys.stderr)
        if result["errors"]:
            return 1
        print(f"Skill size baseline passed ({len(result['exceptions'])} reviewed exceptions).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
