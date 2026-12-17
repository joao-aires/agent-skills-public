import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("relationships", ROOT / "scripts/skill_relationships.py")
relationships = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(relationships)


def write_skill(root, name, body, frontmatter=(), plugin="example"):
    lines = ["---", f"name: {name}", "description: Placeholder skill."]
    lines.extend(frontmatter)
    lines.extend(["---", "", body, ""])
    path = root / "plugins" / plugin / "skills" / name
    path.mkdir(parents=True, exist_ok=True)
    (path / "SKILL.md").write_text("\n".join(lines))


class RouterTests(unittest.TestCase):
    def validate(self, skills):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, (body, frontmatter) in skills.items():
                write_skill(root, name, body, frontmatter)
            return relationships.validate_routers(root, relationships.load_skills(root))

    def test_explicit_router_to_model_invoked_skill_passes(self):
        failures = self.validate(
            {
                "alpha": ("Do the work.", ()),
                "alias": (
                    'Call the Skill tool with "alpha".',
                    ("disable-model-invocation: true",),
                ),
            }
        )
        self.assertEqual(failures, [])

    def test_router_must_be_explicit_only(self):
        failures = self.validate(
            {
                "alpha": ("Do the work.", ()),
                "alias": ('Call the Skill tool with "alpha".', ()),
            }
        )
        self.assertTrue(any("must set disable-model-invocation" in failure for failure in failures))

    def test_router_must_stay_user_invocable(self):
        failures = self.validate(
            {
                "alpha": ("Do the work.", ()),
                "alias": (
                    'Call the Skill tool with "alpha".',
                    ("disable-model-invocation: true", "user-invocable: false"),
                ),
            }
        )
        self.assertTrue(any("must stay user-invocable" in failure for failure in failures))

    def test_router_target_must_exist(self):
        failures = self.validate(
            {
                "alias": (
                    'Call the Skill tool with "missing".',
                    ("disable-model-invocation: true",),
                ),
            }
        )
        self.assertTrue(any("targets unknown skill missing" in failure for failure in failures))

    def test_router_target_must_be_model_invoked(self):
        failures = self.validate(
            {
                "alpha": ("Do the work.", ("disable-model-invocation: true",)),
                "alias": (
                    'Call the Skill tool with "alpha".',
                    ("disable-model-invocation: true",),
                ),
            }
        )
        self.assertTrue(any("targets explicit-only skill alpha" in failure for failure in failures))

    def test_router_cannot_chain(self):
        failures = self.validate(
            {
                "gamma": ("Do the work.", ()),
                "beta": (
                    'Call the Skill tool with "gamma".',
                    ("disable-model-invocation: true",),
                ),
                "alpha": (
                    'Call the Skill tool with "beta".',
                    ("disable-model-invocation: true",),
                ),
            }
        )
        self.assertTrue(any("chains to router beta" in failure for failure in failures))

    def test_router_cannot_target_itself(self):
        failures = self.validate(
            {
                "alpha": (
                    'Call the Skill tool with "alpha".',
                    ("disable-model-invocation: true",),
                ),
            }
        )
        self.assertTrue(any("targets itself" in failure for failure in failures))

    def test_two_targets_are_both_checked(self):
        failures = self.validate(
            {
                "alpha": ("Do the work.", ()),
                "beta": ("Do other work.", ()),
                "alias": (
                    'Call the Skill tool twice, for "alpha" and "missing".',
                    ("disable-model-invocation: true",),
                ),
            }
        )
        self.assertEqual(len(failures), 1)
        self.assertIn("targets unknown skill missing", failures[0])

    def test_quoted_text_outside_the_router_call_is_ignored(self):
        failures = self.validate(
            {
                "alpha": ('Say "missing" in the output, but do the work.', ()),
            }
        )
        self.assertEqual(failures, [])


FALLBACK = (
    "Without installed expertise, use project evidence and primary sources, "
    "and keep the activity's outcome, acceptance and stopping point."
)
STACK = (
    "- **Stack.** For the idioms, commands and failure modes of the affected technology, "
    "use installed stack expertise when it is available."
)


def composition(*lines):
    return "## Composition\n\n" + "\n".join(lines) + "\n"


class CompositionTests(unittest.TestCase):
    def validate(self, skills):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, (body, plugin) in skills.items():
                write_skill(root, name, body, plugin=plugin)
            return relationships.validate_compositions(root, relationships.load_skills(root), set())

    def test_typed_connection_with_fallback_passes(self):
        failures = self.validate({"beta": (composition(STACK, "", FALLBACK), "example")})
        self.assertEqual(failures, [])

    def test_calling_activity_fallback_passes(self):
        fallback = FALLBACK.replace("the activity's", "the calling activity's")
        failures = self.validate({"beta": (composition(STACK, "", fallback), "example")})
        self.assertEqual(failures, [])

    def test_all_six_types_are_accepted(self):
        lines = [
            f"- **{kind}.** For a need, use installed matching expertise when it is available."
            for kind in relationships.CONNECTION_TYPES
        ]
        failures = self.validate({"beta": (composition(*lines, "", FALLBACK), "example")})
        self.assertEqual(failures, [])

    def test_unknown_type_is_reported(self):
        line = "- **Tooling.** For a need, use installed matching expertise when it is available."
        failures = self.validate({"beta": (composition(line, "", FALLBACK), "example")})
        self.assertEqual(len(failures), 1)
        self.assertIn("not a typed connection", failures[0])

    def test_free_wording_is_reported(self):
        line = "- **Stack.** Read the stack guide if you have one."
        failures = self.validate({"beta": (composition(line, "", FALLBACK), "example")})
        self.assertEqual(len(failures), 1)
        self.assertIn("Stack connection must read", failures[0])

    def test_missing_fallback_is_reported(self):
        failures = self.validate({"beta": (composition(STACK), "example")})
        self.assertTrue(any("standard fallback" in failure for failure in failures))

    def test_section_without_connection_is_reported(self):
        failures = self.validate({"beta": (composition(FALLBACK), "example")})
        self.assertTrue(any("declares no connection" in failure for failure in failures))

    def test_skill_name_in_section_is_reported_even_in_package(self):
        line = "- **Discipline.** For depth, use installed `alpha` expertise when it is available."
        failures = self.validate(
            {
                "alpha": ("Do the work.", "example"),
                "beta": (composition(line, "", FALLBACK), "example"),
            }
        )
        self.assertTrue(any("composition names skill alpha" in failure for failure in failures))

    def test_skill_link_in_section_is_reported(self):
        line = "- **Discipline.** For depth, use installed [alpha](../alpha/SKILL.md) expertise when it is available."
        failures = self.validate(
            {
                "alpha": ("Do the work.", "example"),
                "beta": (composition(line, "", FALLBACK), "example"),
            }
        )
        self.assertTrue(any("composition links skill alpha" in failure for failure in failures))

    def test_reliance_without_section_is_reported(self):
        body = (
            "When the affected stack has installed expertise or guidance, read it "
            "and carry its conclusions."
        )
        failures = self.validate({"beta": (body, "example")})
        self.assertEqual(len(failures), 1)
        self.assertIn("without a ## Composition section", failures[0])

    def test_installed_guidance_without_section_is_reported(self):
        failures = self.validate({"beta": ("Use installed delivery-pipeline guidance.", "example")})
        self.assertTrue(any("without a ## Composition section" in failure for failure in failures))

    def test_quoted_and_code_examples_are_not_reliance(self):
        body = (
            'Write "use installed stack expertise when it is available" in the section.\n\n'
            "```markdown\n- use installed stack expertise\n```\n\n"
            "Without installed expertise, keep the bar."
        )
        failures = self.validate({"beta": (body, "example")})
        self.assertEqual(failures, [])

    def test_managed_skill_is_skipped(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root, "beta", "Use installed delivery-pipeline guidance.")
            skills = relationships.load_skills(root)
            self.assertEqual(relationships.validate_compositions(root, skills, {"beta"}), [])

    def test_connections_are_parsed_in_order(self):
        line = "- **Communication.** For docs, use installed writing expertise when it is available."
        body = composition(STACK, line, "", FALLBACK)
        self.assertEqual(relationships.composition_connections(body), ["Stack", "Communication"])


class CrossPackageNameTests(unittest.TestCase):
    def validate(self, skills, managed=frozenset()):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, (body, plugin) in skills.items():
                write_skill(root, name, body, plugin=plugin)
            return relationships.validate_cross_package_names(
                root, relationships.load_skills(root), set(managed)
            )

    def test_same_package_name_passes(self):
        failures = self.validate(
            {"alpha-skill": ("Do it.", "example"), "beta": ("Use `alpha-skill` here.", "example")}
        )
        self.assertEqual(failures, [])

    def test_other_package_skill_name_is_reported(self):
        failures = self.validate(
            {"alpha-skill": ("Do it.", "other"), "beta": ("Use `alpha-skill` here.", "example")}
        )
        self.assertEqual(len(failures), 1)
        self.assertIn("names alpha-skill from plugin other", failures[0])

    def test_other_plugin_name_is_reported(self):
        failures = self.validate(
            {"alpha": ("Do it.", "other-pack"), "beta": ("Install `other-pack` first.", "example")}
        )
        self.assertEqual(len(failures), 1)
        self.assertIn("names plugin other-pack", failures[0])

    def test_link_into_other_plugin_is_reported(self):
        failures = self.validate(
            {
                "alpha": ("Do it.", "other"),
                "beta": ("Read [alpha](../../../other/skills/alpha/SKILL.md).", "example"),
            }
        )
        self.assertEqual(len(failures), 1)
        self.assertIn("links into plugin other", failures[0])

    def test_reference_files_are_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root, "alpha-skill", "Do it.", plugin="other")
            write_skill(root, "beta", "Do it.")
            reference = root / "plugins/example/skills/beta/references/notes.md"
            reference.parent.mkdir()
            reference.write_text("See `alpha-skill`.\n")
            failures = relationships.validate_cross_package_names(
                root, relationships.load_skills(root), set()
            )
            self.assertEqual(len(failures), 1)
            self.assertIn("references/notes.md:1", failures[0])

    def test_managed_skill_is_skipped(self):
        failures = self.validate(
            {"alpha-skill": ("Do it.", "other"), "beta": ("Use `alpha-skill` here.", "example")},
            managed={"beta"},
        )
        self.assertEqual(failures, [])

    def test_lone_word_is_not_checked(self):
        failures = self.validate(
            {"test": ("Do it.", "other"), "beta": ("Run `test` locally.", "example")}
        )
        self.assertEqual(failures, [])

    def test_repository_compositions_pass(self):
        self.assertEqual(
            relationships.validate_compositions(ROOT, relationships.load_skills(ROOT)), []
        )

    def test_repository_has_no_cross_package_names(self):
        self.assertEqual(
            relationships.validate_cross_package_names(ROOT, relationships.load_skills(ROOT)), []
        )


class HandoffCoverageTests(unittest.TestCase):
    def matrix(self, root, rows):
        path = root / "plugins/sdlc/skills/system/references/handoff.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        body = ["## Phase handoff matrix", "", "| From | To |", "| --- | --- |"]
        body.extend(f"| {row} | Testing |" for row in rows)
        path.write_text("\n".join(body) + "\n")

    def test_repository_covers_every_phase(self):
        self.assertEqual(relationships.validate_handoff_coverage(ROOT), [])

    def test_missing_phase_row_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.matrix(root, ["Planning"])
            failures = relationships.validate_handoff_coverage(root)
            self.assertTrue(any("phase requirements has no row" in failure for failure in failures))

    def test_unmapped_row_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.matrix(
                root,
                [
                    "Planning",
                    "Requirements",
                    "Design",
                    "Implementation preparation",
                    "Implementation",
                    "Testing",
                    "Deployment",
                    "Maintenance",
                    "Incident",
                    "Postmortem",
                    "Any reopen",
                    "Nonsense boundary",
                ],
            )
            failures = relationships.validate_handoff_coverage(root)
            self.assertEqual(len(failures), 1)
            self.assertIn("is not a work state or wildcard", failures[0])

    def test_unknown_handoff_target_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.matrix(root, ["Planning"])
            path = root / "plugins/sdlc/skills/system/references/handoff.md"
            path.write_text(
                "## Phase handoff matrix\n\n| From | To |\n| --- | --- |\n"
                "| Planning | Nonsense target |\n"
            )
            failures = relationships.validate_handoff_coverage(root)
            self.assertTrue(any("Nonsense target" in failure and "not a work state" in failure for failure in failures))

    def test_missing_matrix_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "plugins/sdlc/skills/system/references/handoff.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# Handoff\n\nNo matrix here.\n")
            self.assertEqual(
                relationships.validate_handoff_coverage(root),
                ["handoff matrix not found or empty"],
            )


ACTIVITY = ["metadata:", "  kind: activity"]
ROUTES = {"work_types": [
    {"id": "bug", "route": [
        {"activity": "intake", "depth": "light"},
        {"activity": "analyze", "depth": "light"},
        {"activity": "fix", "depth": "full"},
        {"activity": "test", "depth": "full"}]},
    {"id": "epic", "route": [
        {"activity": "intake", "depth": "full"},
        {"for_each": "milestone", "steps": [
            {"activity": "analyze", "depth": "full"},
            {"activity": "plan", "depth": "full"}]}],
     "returns_to": {"activity": "intake", "ticket_route": [
         {"activity": "intake", "depth": "light"},
         {"activity": "design", "depth": "light"},
         {"activity": "implement", "depth": "full"}]}},
]}


def glance(next_line="none.", order=("First", "Produces", "Stops at", "Next"), stops_at="the result."):
    values = {"First": "read it.", "Produces": "a record.", "Stops at": stops_at, "Next": next_line}
    return "Intro.\n\n## At a glance\n\n" + "\n".join(f"- **{k}:** {values[k]}" for k in order) + "\n\n## Work\n\nBody.\n"


class AtAGlanceTests(unittest.TestCase):
    def validate(self, skills, plugin="sdlc", stops=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            data = root / relationships.WORK_TYPES
            data.parent.mkdir(parents=True)
            data.write_text(__import__("json").dumps({**ROUTES, "stops": stops or {}}))
            for name, (body, frontmatter) in skills.items():
                write_skill(root, name, body, frontmatter, plugin=plugin)
            return relationships.validate_at_a_glance(root, relationships.load_skills(root), set())

    def test_successors_skip_light_checks_and_follow_loops(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            data = root / relationships.WORK_TYPES
            data.parent.mkdir(parents=True)
            data.write_text(__import__("json").dumps(ROUTES))
            found = relationships.route_successors(root)
        self.assertEqual(found["intake"], {"fix", "analyze", "implement"})
        self.assertEqual(found["plan"], {"analyze", "intake"})
        self.assertEqual(found["fix"], {"test"})

    def test_block_naming_its_successors_passes(self):
        self.assertEqual(self.validate({"fix": (glance("Load the `test` skill, then `review`."), ACTIVITY)}), [])
        self.assertEqual(self.validate({"intake": (glance("the `fix`, `analyze` or `implement` skill."), ACTIVITY)}), [])
        self.assertEqual(self.validate({"fix": (glance("suggest `/test` to the user."), ACTIVITY)}), [])

    def test_successor_named_as_a_bare_verb_is_reported(self):
        failures = self.validate({"fix": (glance("`test`, then `review`."), ACTIVITY)})
        self.assertIn("as skills to load: test", failures[0])

    def test_stop_kind_wording_is_checked(self):
        check = self.validate({"plan": (glance("the `analyze` and `intake` skill."), ACTIVITY)}, stops={"plan": "check"})
        self.assertIn("accepted only on the user's answer", check[0])
        accepted = glance("the `analyze` and `intake` skill.", stops_at="the plan, accepted only on their answer.")
        self.assertEqual(self.validate({"plan": (accepted, ACTIVITY)}, stops={"plan": "check"}), [])
        loop = self.validate({"fix": (glance("the `test` skill."), ACTIVITY)}, stops={"fix": "continue"})
        self.assertIn("without asking", loop[0])

    def test_missing_block_is_reported(self):
        failures = self.validate({"fix": ("Intro.\n\n## Work\n\nBody.\n", ACTIVITY)})
        self.assertIn("first section must be ## At a glance", failures[0])

    def test_items_out_of_order_are_reported(self):
        failures = self.validate({"fix": (glance("`test`.", ("First", "Stops at", "Produces", "Next")), ACTIVITY)})
        self.assertIn("must list First, Produces, Stops at, Next", failures[0])

    def test_missing_successor_is_reported(self):
        failures = self.validate({"intake": (glance("the `fix` skill."), ACTIVITY)})
        self.assertIn("as skills to load: analyze, implement", failures[0])

    def test_non_activities_and_other_packages_skip_the_route_check(self):
        self.assertEqual(self.validate({"helper": ("Body.\n", ["metadata:", "  kind: method"])}), [])
        self.assertEqual(self.validate({"intake": (glance(), ACTIVITY)}, plugin="strategy"), [])


if __name__ == "__main__":
    unittest.main()
