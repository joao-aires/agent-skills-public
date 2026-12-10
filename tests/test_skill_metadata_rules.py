import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("skill_metadata", ROOT / "scripts/skill_metadata.py")
skill_metadata = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(skill_metadata)


def write_skill(root, plugin_name="example", **overrides):
    fields = {
        "invocation": "agent",
        "kind": "method",
        "domain": "development",
        "phase": "design",
        "scope": "generic",
    }
    fields.update(overrides)
    metadata = "\n".join(f"  {key}: {value}" for key, value in fields.items())
    plugin = root / "plugins" / plugin_name
    plugin.mkdir(parents=True)
    (plugin / "plugin.json").write_text(
        '{"name": "%s", "extensions": {"com.joao-aires.agent-skills": {"pack": "sdlc"}}}' % plugin_name)
    path = plugin / "skills/example-skill"
    path.mkdir(parents=True)
    (path / "SKILL.md").write_text(
        "---\n"
        "name: example-skill\n"
        "description: Placeholder skill for metadata tests.\n"
        "user-invocable: false\n"
        f"metadata:\n{metadata}\n"
        "---\n\nExample body.\n"
    )
    return path / "SKILL.md"


class InvocationLabelTests(unittest.TestCase):
    def test_agent_label_allows_no_user_surface(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = write_skill(Path(directory), invocation="agent")
            self.assertIsNotNone(skill_metadata.validate_local_skill_classification(skill))

    def test_user_label_requires_a_user_surface(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = write_skill(Path(directory), invocation="user")
            with self.assertRaisesRegex(ValueError, "requires a user surface"):
                skill_metadata.validate_local_skill_classification(skill)

    def test_both_label_allows_no_direct_command(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = write_skill(Path(directory), invocation="both")
            self.assertIsNotNone(skill_metadata.validate_local_skill_classification(skill))


class PhasePluginTests(unittest.TestCase):
    def test_strategy_phases_belong_only_to_the_strategy_plugin(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = write_skill(Path(directory), phase="commit")
            with self.assertRaisesRegex(ValueError, "only for the strategy plugin"):
                skill_metadata.validate_local_skill_classification(skill)

    def test_strategy_plugin_rejects_sdlc_phases(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = write_skill(Path(directory), plugin_name="strategy", phase="planning")
            with self.assertRaisesRegex(ValueError, "not for the strategy plugin"):
                skill_metadata.validate_local_skill_classification(skill)

    def test_strategy_plugin_accepts_strategy_phases_and_cross_phase(self):
        for phase in ("understand", "choose", "commit", "review", "cross-phase"):
            with self.subTest(phase=phase), tempfile.TemporaryDirectory() as directory:
                skill = write_skill(Path(directory), plugin_name="strategy", phase=phase)
                self.assertIsNotNone(skill_metadata.validate_local_skill_classification(skill))

    def test_other_plugins_accept_sdlc_phases_and_cross_phase(self):
        for phase in ("maintenance", "implementation", "cross-phase"):
            with self.subTest(phase=phase), tempfile.TemporaryDirectory() as directory:
                skill = write_skill(Path(directory), phase=phase)
                self.assertIsNotNone(skill_metadata.validate_local_skill_classification(skill))

    def test_sdlc_activities_take_one_phase_and_methods_may_be_cross_phase(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = write_skill(Path(directory), plugin_name="sdlc", kind="activity", phase="cross-phase")
            with self.assertRaisesRegex(ValueError, "sdlc activity belongs to one SDLC phase"):
                skill_metadata.validate_local_skill_classification(skill)
        with tempfile.TemporaryDirectory() as directory:
            skill = write_skill(Path(directory), plugin_name="sdlc", kind="method", phase="cross-phase")
            self.assertIsNotNone(skill_metadata.validate_local_skill_classification(skill))


if __name__ == "__main__":
    unittest.main()
