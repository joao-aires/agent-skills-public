import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('marketplace', Path(__file__).resolve().parents[1] / 'scripts/build_plugin_marketplaces.py')
marketplace = importlib.util.module_from_spec(spec)
spec.loader.exec_module(marketplace)


class PluginMarketplaceTests(unittest.TestCase):
    def test_lists_each_built_bundle_with_its_manifest_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            built = Path(tmp)
            for name, version in (('strategy', '1.2.0'), ('development', '3.0.0')):
                (built / name).mkdir()
                (built / name / 'plugin.json').write_text(json.dumps(
                    {'name': name, 'version': version, 'description': f'{name} bundle'}))
            (built / 'notes').mkdir()

            count = marketplace.write_marketplaces(built, 'agent-skills-public', 'Owner')

            data = json.loads((built / '.claude-plugin' / 'marketplace.json').read_text())
            self.assertEqual(count, 2)
            self.assertEqual(data['name'], 'agent-skills-public')
            self.assertEqual(data['owner'], {'name': 'Owner'})
            self.assertEqual(data['plugins'], [
                {'name': 'development', 'source': './development', 'description': 'development bundle', 'version': '3.0.0'},
                {'name': 'strategy', 'source': './strategy', 'description': 'strategy bundle', 'version': '1.2.0'},
            ])
            codex = json.loads((built / '.agents/plugins/marketplace.json').read_text())
            self.assertEqual(codex['name'], data['name'])
            self.assertEqual([p['name'] for p in codex['plugins']], ['development', 'strategy'])
            for entry in codex['plugins']:
                self.assertEqual(entry['source'], {'source': 'local', 'path': './' + entry['name']})
                self.assertTrue((built / entry['source']['path'] / 'plugin.json').is_file())
                self.assertEqual(entry['policy'], {'installation': 'AVAILABLE', 'authentication': 'ON_INSTALL'})
                self.assertEqual(entry['category'], 'Productivity')

    def test_entries_show_the_display_name_and_keep_the_plugin_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = json.dumps({'name': 'sdlc', 'version': '1.0.0', 'description': 'd', 'extensions': {
                'com.joao-aires.agent-skills': {'pack': 'sdlc', 'display_name': 'Conditor SDLC'}}})
            for folder in (root / 'plugins/sdlc', root / 'built/sdlc'):
                folder.mkdir(parents=True)
                (folder / 'plugin.json').write_text(manifest)
            marketplace.write_marketplaces(root / 'built', 'agent-skills-public', 'Owner')
            built = json.loads((root / 'built/.claude-plugin/marketplace.json').read_text())
            repository = marketplace.repository_catalog(root, 'agent-skills-public', 'Owner')
            for data in (built, repository):
                self.assertEqual(data['plugins'][0]['name'], 'sdlc')
                self.assertEqual(data['plugins'][0]['displayName'], 'Conditor SDLC')

    def test_refuses_to_overwrite_an_existing_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            built = Path(tmp)
            for relative in ('.claude-plugin/marketplace.json', '.agents/plugins/marketplace.json'):
                with self.subTest(relative=relative):
                    target = built / relative
                    target.parent.mkdir(parents=True)
                    target.write_text('existing catalog')
                    with self.assertRaises(FileExistsError):
                        marketplace.write_marketplaces(built, 'agent-skills-public', 'Owner')
                    self.assertEqual(target.read_text(), 'existing catalog')
                    self.assertEqual(list(built.rglob('marketplace.json')), [target])
                    target.unlink()

    def test_rejects_empty_output_without_writing_catalogs(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, 'No built plugin'):
                marketplace.write_marketplaces(Path(tmp), 'test', 'Owner')
            self.assertEqual(list(Path(tmp).rglob('marketplace.json')), [])

    def test_rejects_a_source_that_does_not_match_the_plugin_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            plugin = Path(tmp) / 'wrong-folder'
            plugin.mkdir()
            (plugin / 'plugin.json').write_text(json.dumps({'name': 'development', 'version': '1.0.0'}))
            with self.assertRaisesRegex(ValueError, 'does not match'):
                marketplace.write_marketplaces(Path(tmp), 'test', 'Owner')
            self.assertEqual(list(Path(tmp).rglob('marketplace.json')), [])

    def test_repository_catalog_points_at_built_bundles_on_the_distribution_branch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, version in (('strategy', '1.2.0'), ('sdlc', '2.0.0')):
                (root / 'plugins' / name).mkdir(parents=True)
                (root / 'plugins' / name / 'plugin.json').write_text(json.dumps(
                    {'name': name, 'version': version, 'description': f'{name} bundle'}))

            data = marketplace.repository_catalog(root, 'agent-skills-public', 'Owner')

            self.assertEqual(data['owner'], {'name': 'Owner'})
            self.assertEqual([p['name'] for p in data['plugins']], ['sdlc', 'strategy'])
            self.assertEqual(data['plugins'][0], {
                'name': 'sdlc',
                'source': {'source': 'git-subdir', 'url': marketplace.REPOSITORY_URL,
                           'path': 'sdlc', 'ref': 'claude-marketplace'},
                'description': 'sdlc bundle',
                'version': '2.0.0',
            })

    def test_committed_repository_catalog_is_current(self):
        root = Path(__file__).resolve().parents[1]
        expected = marketplace.render(marketplace.repository_catalog(root, 'agent-skills-public', 'João Aires'))
        self.assertEqual((root / marketplace.CATALOG).read_text(), expected,
                         'Regenerate with: python scripts/build_plugin_marketplaces.py --repository .')


if __name__ == '__main__':
    unittest.main()
