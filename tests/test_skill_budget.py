from depot_fixture import write_depot
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "tests/skill_size_baseline.json"
SPEC = importlib.util.spec_from_file_location("audit_skill_sizes", ROOT / "scripts/audit_skill_sizes.py")
audit_skill_sizes = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit_skill_sizes)


def write_skill(root, plugin, name, lines, references=False):
    skill = root / "plugins" / plugin / "skills" / name
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("Guidance line.\n" * lines)
    if references:
        (skill / "references").mkdir()
        (skill / "references/detail.md").write_text("Conditional detail.\n")
    return skill


def write_baseline(root, exceptions):
    path = root / "skill_size_baseline.json"
    path.write_text(json.dumps({"schemaVersion": 1, "exceptions": exceptions}))
    return path


class SkillBudgetTests(unittest.TestCase):
    def test_repository_passes_with_its_committed_exceptions(self):
        result = audit_skill_sizes.audit(ROOT, BASELINE)
        self.assertEqual(result["errors"], [])
        over = {item["path"] for item in result["over_local"]}
        self.assertIn("plugins/strategy/skills/business-strategy", over)
        self.assertIn("plugins/strategy/skills/business-strategy", result["exceptions"])

    def test_new_local_skill_over_the_limit_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root, "example", "large", 201, references=True)
            result = audit_skill_sizes.audit(root, write_baseline(root, {}))
            self.assertTrue(any("not in the baseline" in error for error in result["errors"]))

    def test_over_limit_local_skill_without_references_fails_even_when_baselined(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root, "example", "large", 201)
            baseline = write_baseline(root, {
                "plugins/example/skills/large": {"reason": "Fixture exception."},
            })
            result = audit_skill_sizes.audit(root, baseline)
            self.assertTrue(any("without a references/ directory" in error
                                for error in result["errors"]))
            self.assertFalse(any("not in the baseline" in error
                                 for error in result["errors"]))

    def test_managed_snapshot_is_reported_but_not_gated(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            upstream = root / "upstream"
            (upstream / "references").mkdir(parents=True)
            (upstream / "SKILL.md").write_text("Upstream guidance.\n" * 300)
            (upstream / "references/detail.md").write_text("Upstream detail.\n")
            (root / "plugins/example").mkdir(parents=True)
            write_depot(root, [{
                "name": "managed-large",
                "plugin": "example",
                "repository": str(upstream),
                "commit": "a" * 40,
                "path": ".",
                "license": "MIT",
                "license_path": None,
            }])
            write_skill(root, "example", "local-small", 20)

            result = audit_skill_sizes.audit(root, write_baseline(root, {}))
            self.assertEqual(result["errors"], [])
            self.assertEqual([item["path"] for item in result["managed"]],
                             ["plugins/example/skills/managed-large"])
            self.assertEqual([item["path"] for item in result["over_managed"]],
                             ["plugins/example/skills/managed-large"])


if __name__ == "__main__":
    unittest.main()
