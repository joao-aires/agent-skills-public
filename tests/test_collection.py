from depot_fixture import write_depot
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("collection", Path(__file__).resolve().parents[1] / "scripts/check_collection.py")
collection = importlib.util.module_from_spec(spec)
spec.loader.exec_module(collection)


class CollectionTests(unittest.TestCase):
    def fixture(self, root):
        (root / "docs").mkdir()
        (root / "README.md").write_text("[Start](docs/usage.md#start)\n")
        (root / "AGENTS.md").write_text("Instructions\n")
        (root / "docs/usage.md").write_text("# Start\n")
        (root / "scripts").mkdir()
        (root / "scripts/retired-skill-names.txt").write_text("# retired\nold-name\n")

    def test_broken_heading_and_stale_name_fail_but_fenced_examples_do_not(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_depot(root)
            self.fixture(root)
            self.assertFalse(collection.check_links(root)[0])
            (root / "README.md").write_text("[Start](docs/usage.md#missing)\nUse `old-name`.\n```md\n[Example](missing.md)\n```\n")
            errors, _ = collection.check_links(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("missing heading" in error for error in errors))
            self.assertTrue(any("obsolete skill" in error for error in errors))
            nested = root / "docs/maintainers"
            nested.mkdir()
            (nested / "sources.md").write_text("[Missing](absent.md)\n")
            errors, _ = collection.check_links(root)
            self.assertTrue(any("maintainers/sources.md: missing absent.md" in error for error in errors))

    def test_retired_names_are_not_current_skills(self):
        root = Path(__file__).resolve().parents[1]
        current = {path.parent.name for path in root.glob("plugins/*/skills/*/SKILL.md")}
        self.assertFalse(collection.retired_names(root) & current)

    def test_svg_sources_must_parse_as_svg_xml(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            images = root / "docs/images"
            images.mkdir(parents=True)
            svg = images / "cycle.svg"
            svg.write_text('<svg xmlns="http://www.w3.org/2000/svg"><text>A &amp; B</text></svg>')
            self.assertEqual(collection.check_svg_xml(root), [])

            svg.write_text('<svg xmlns="http://www.w3.org/2000/svg"><text>A & B</text></svg>')
            self.assertTrue(any("invalid SVG XML" in e for e in collection.check_svg_xml(root)))

            svg.write_text('<svg xmlns="http://www.w3.org/2000/svg"><g></svg>')
            self.assertTrue(any("invalid SVG XML" in e for e in collection.check_svg_xml(root)))

            svg.write_text('<html xmlns="http://www.w3.org/1999/xhtml"/>')
            self.assertTrue(any("invalid SVG root element" in e for e in collection.check_svg_xml(root)))


    def test_retired_skill_names_in_prose_and_link_labels_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_depot(root)
            self.fixture(root)
            current = root / 'plugins/example/skills/new-name'
            current.mkdir(parents=True)
            (current / 'SKILL.md').write_text('# New method\n')
            (root / 'docs/usage.md').write_text(
                '# Start\nOld-name is available.\n'
                '[Old name](../plugins/example/skills/new-name/SKILL.md)\n'
            )
            errors, _ = collection.check_links(root)
            self.assertTrue(any('obsolete skill name old-name' in x for x in errors))
            self.assertTrue(any('obsolete skill link label Old name' in x for x in errors))

            # The changelog records history and stays exempt.
            (root / 'CHANGELOG.md').write_text('# Changelog\n- `old-name` merged into `new-name`.\n')
            errors, _ = collection.check_links(root)
            self.assertFalse(any('CHANGELOG.md' in x for x in errors))

            # Historical migration mappings remain intentionally exempt.
            (root / 'docs/usage.md').write_text(
                '# Start\nSee [reference](https://example.com/something/old-name/guide).\n'
            )
            self.assertFalse(collection.check_links(root)[0])


    def test_source_catalogue_rejects_drift_and_malformed_ownership(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_depot(root)
            skill = root / "plugins/example/skills/local-method"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("# Local method\n")
            (skill.parent.parent / "plugin.json").write_text('{"name":"example"}')
            sources = root / "docs/maintainers/sources.md"
            sources.parent.mkdir(parents=True)
            valid = (
                "The collection has 1 independent packages and 1 skills: 1 local and 0 acquired.\n"
                "| Plugin | Applicability | Skills | Responsibility |\n"
                "| --- | --- | --- | --- |\n"
                "| `example` | Generic | 1 | Test bundle. |\n"
                "### Setup, repository and delivery ownership\n"
                "<details>\n<summary>All 1 skills and their current owners</summary>\n"
                "| Skill | Origin | Plugin |\n| --- | --- | --- |\n"
                "| [local-method](../../plugins/example/skills/local-method/SKILL.md) | Local | `example` |\n"
                "</details>\n"
            )
            sources.write_text(valid)
            self.assertEqual(collection.check_source_catalogue(root), [])
            sources.write_text(valid.replace("1 skills: 1 local", "2 skills: 1 local"))
            self.assertTrue(any("totals" in e for e in collection.check_source_catalogue(root)))
            sources.write_text(valid.replace("| `example` | Generic | 1 | Test bundle. |",
                                             "| `example` | Generic | 2 | Test bundle. |"))
            self.assertTrue(any("declares" in e for e in collection.check_source_catalogue(root)))
            sources.write_text(valid.replace("| Local | `example` |", "| Local | `wrong` |"))
            self.assertTrue(any("skills missing" in e for e in collection.check_source_catalogue(root)))
            sources.write_text(valid.replace(" | Local | `example` |", " | Local | `example` | broken |"))
            self.assertTrue(any("malformed skill row" in e for e in collection.check_source_catalogue(root)))

    def test_missing_resource_and_extra_skill_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "plugins/example"
            skill = source / "skills/local"
            skill.mkdir(parents=True)
            (source / "plugin.json").write_text('{}')
            (skill / "SKILL.md").write_text('Local')
            (skill / "resource.txt").write_text('Keep this resource')
            write_depot(root)
            built = root / "built"
            shutil.copytree(root / "plugins", built)
            (built / "example/UPSTREAM-NOTICES.json").write_text('[]')
            claude = built / "example/.claude-plugin/plugin.json"
            claude.parent.mkdir()
            claude.write_text('{}')
            cursor = built / "example/.cursor-plugin/plugin.json"
            cursor.parent.mkdir()
            cursor.write_text('{"skills": "./skills/"}')
            self.assertFalse(collection.check_built(root, built)[0])
            stray = built / "example/skills/local/notes.txt"
            stray.write_text('left behind')
            self.assertEqual(collection.check_built(root, built)[0], ["example: unexpected file skills/local/notes.txt"])
            stray.unlink()
            cursor.write_text('{}')
            self.assertTrue(any(".cursor-plugin/plugin.json differs" in e for e in collection.check_built(root, built)[0]))
            cursor.write_text('{"skills": "./skills/"}')
            claude.write_text('{"name": "example"}')
            self.assertTrue(any("differs" in e for e in collection.check_built(root, built)[0]))
            claude.unlink()
            self.assertTrue(any("missing .claude-plugin" in e for e in collection.check_built(root, built)[0]))
            claude.write_text('{}')
            nested = built / "example/skills/local/.claude-plugin"
            nested.mkdir()
            self.assertTrue(any("nested plugin manifest" in e for e in collection.check_built(root, built)[0]))
            nested.rmdir()
            (built / "example/skills/local/resource.txt").unlink()
            (built / "example/skills/old-name").mkdir()
            errors, _ = collection.check_built(root, built)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("resource.txt" in error for error in errors))
            self.assertTrue(any("inventory" in error for error in errors))

    def test_bootstrap_names_only_current_skills(self):
        self.assertEqual(collection.check_bootstrap(collection.ROOT), [])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'plugins/sdlc/skills/intake').mkdir(parents=True)
            (root / 'plugins/sdlc/skills/intake/SKILL.md').write_text('')
            (root / 'plugins/sdlc/hooks').mkdir()
            (root / 'plugins/sdlc/hooks/session-bootstrap.md').write_text('Start `sdlc` work with `intake`, or `/triage`.')
            self.assertEqual(collection.check_bootstrap(root),
                             ['plugins/sdlc/hooks/session-bootstrap.md: names unknown skill triage'])

    def test_selected_build_checks_only_requested_packages_but_rejects_extras(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ('workflow', 'technical'):
                skill = root / 'plugins' / name / 'skills' / name
                skill.mkdir(parents=True)
                (skill.parent.parent / 'plugin.json').write_text('{}')
                (skill / 'SKILL.md').write_text('# Self-contained method\n')
            write_depot(root)
            built = root / 'built'
            shutil.copytree(root / 'plugins/workflow', built / 'workflow')
            (built / 'workflow/UPSTREAM-NOTICES.json').write_text('[]')
            (built / 'workflow/.claude-plugin').mkdir()
            (built / 'workflow/.claude-plugin/plugin.json').write_text('{}')
            (built / 'workflow/.cursor-plugin').mkdir()
            (built / 'workflow/.cursor-plugin/plugin.json').write_text('{"skills": "./skills/"}')
            self.assertFalse(collection.check_built(root, built, ['workflow'])[0])
            self.assertTrue(collection.check_built(root, built)[0])
            shutil.copytree(root / 'plugins/technical', built / 'technical')
            self.assertTrue(any('extra=' in error for error in collection.check_built(root, built, ['workflow'])[0]))

    def test_package_resources_reject_cross_package_and_missing_transitive_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            package = root / 'workflow'
            skill = package / 'skills/method'
            (skill / 'references').mkdir(parents=True)
            (skill / 'SKILL.md').write_text('[Details](references/guide.md)\n')
            (skill / 'references/guide.md').write_text('[Required](absent.md)\n')
            errors, _ = collection.check_package_links(package, {'method'}, [])
            self.assertTrue(any('missing resource' in error for error in errors))
            (skill / 'references/guide.md').write_text('[Shared](../../../../outside.md)\n')
            (root / 'outside.md').write_text('Exists, but is not packaged.\n')
            errors, _ = collection.check_package_links(package, {'method'}, [])
            self.assertTrue(any('escapes package' in error for error in errors))
            (skill / 'references/guide.md').write_text('# Detail\n[Local](#detail)\n')
            self.assertFalse(collection.check_package_links(package, {'method'}, [])[0])

    def test_acquired_framing_requires_its_local_resources(self):
        cases = {'ai-framing': ['ai-conventions'],
                 'frontend-framing': ['frontend-conventions']}
        for adaptation, resources in cases.items():
            with self.subTest(adaptation=adaptation), tempfile.TemporaryDirectory() as tmp:
                package = Path(tmp)
                notices = [{'installed_skill': 'specialist', 'adaptations': [adaptation]}]
                self.assertTrue(collection.check_package_links(package, set(), notices)[0])
                for index, resource in enumerate(resources):
                    conventions = package / 'skills' / resource
                    conventions.mkdir(parents=True)
                    (conventions / 'SKILL.md').write_text('# Local implementation\n')
                    errors, _ = collection.check_package_links(package, set(), notices)
                    self.assertEqual(bool(errors), index < len(resources) - 1)

    def test_inline_code_examples_are_not_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_depot(root)
            self.fixture(root)
            (root / 'docs/usage.md').write_text(
                '# Start\nReference it as `![alt](./settings-after.png)`.\n')
            self.assertFalse(collection.check_links(root)[0])

    def test_nested_reference_and_asset_documents_are_scanned(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_depot(root)
            self.fixture(root)
            refs = root / 'plugins/example/skills/method/references'
            refs.mkdir(parents=True)
            (refs / 'detail.md').write_text('[Missing](absent.md)\n')
            errors, _ = collection.check_links(root)
            self.assertTrue(any('detail.md: missing absent.md' in error for error in errors))

    def test_word_like_retired_names_fail_only_as_skill_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_depot(root)
            self.fixture(root)
            current = root / 'plugins/example/skills/implement'
            current.mkdir(parents=True)
            (current / 'SKILL.md').write_text('# Implement\n')
            (root / 'scripts/retired-skill-names.txt').write_text('develop\n')
            # A git branch or a mode named develop is not a skill reference.
            (root / 'docs/usage.md').write_text('# Start\nThe `develop` branch integrates work. The `develop` mode revises a thesis.\n')
            self.assertFalse([e for e in collection.check_links(root)[0] if 'develop' in e])
            for text in ('Use `develop` for this.', 'The `develop` activity.', 'In `develop` or `implement`.'):
                (root / 'docs/usage.md').write_text('# Start\n' + text + '\n')
                self.assertTrue(any('obsolete skill name develop' in e for e in collection.check_links(root)[0]), text)

    def test_diagrams_must_not_name_retired_skills(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_depot(root)
            self.fixture(root)
            (root / 'docs/images').mkdir()
            (root / 'docs/images/flow.svg').write_text('<svg><text>new-name</text></svg>\n')
            self.assertFalse(collection.check_links(root)[0])
            (root / 'docs/images/flow.svg').write_text('<svg><text>old-name</text></svg>\n')
            self.assertTrue(any('obsolete skill name old-name' in error
                                for error in collection.check_links(root)[0]))

    def test_gitattributes_covers_every_acquired_destination(self):
        root = Path(__file__).resolve().parents[1]
        if not (root / 'agent-depot.json').exists():
            self.skipTest('no acquisition manifest')
        depot = json.loads((root / 'agent-depot.json').read_text())
        expected = {a.get('destination') or a['metadata']['destination']
                    for a in depot['artifacts'].values()}
        attributed = {line.split('/**')[0] for line in (root / '.gitattributes').read_text().splitlines()
                      if line and not line.startswith('#')}
        self.assertEqual(attributed, expected)
