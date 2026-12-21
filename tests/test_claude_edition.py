import json
from pathlib import Path
import re
import runpy
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FREE = runpy.run_path(str(ROOT / 'scripts/build-free-edition.py'))
CLAUDE = runpy.run_path(str(ROOT / 'scripts/build-claude-edition.py'))


class ClaudeEditionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.output = Path(cls.temp.name)
        cls.receipt = FREE['package'](ROOT, cls.output / 'first')
        cls.name = next(name for name, item in cls.receipt['artifacts'].items()
                        if item.get('format') == 'claude-skill')
        with zipfile.ZipFile(cls.output / 'first' / cls.name) as archive:
            archive.extractall(cls.output / 'extracted')
        cls.skill = cls.output / 'extracted/thinkwithblack-365'

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_upload_has_one_root_and_all_original_materials(self):
        with zipfile.ZipFile(self.output / 'first' / self.name) as archive:
            self.assertEqual({Path(name).parts[0] for name in archive.namelist()},
                             {'thinkwithblack-365'})
            self.assertTrue(all('..' not in Path(name).parts for name in archive.namelist()))
        self.assertEqual(FREE['skill_metadata'](self.skill / 'SKILL.md')['name'],
                         self.skill.name)
        self.assertEqual({p.name for p in self.skill.iterdir()}, {'SKILL.md', 'resources'})
        manifest, generated = FREE['verify'](ROOT)
        expected = (set(FREE['source_files'](manifest)) | set(generated)) - CLAUDE['RESOURCE_EXCLUDED']
        actual = {str(p.relative_to(self.skill / 'resources'))
                  for p in (self.skill / 'resources').rglob('*') if p.is_file()}
        self.assertEqual(actual, expected)
        for rel in expected:
            self.assertEqual((self.skill / 'resources' / rel).read_bytes(),
                             (ROOT / rel).read_bytes(), rel)
        artifact = self.receipt['artifacts'][self.name]
        self.assertEqual((artifact['methodCount'], artifact['supplementCount']), (365, 9)
        for skill in ('japanese-humanizer', 'humanize-ja'):
            self.assertIn(f'packs/{skill}.md', actual))
        self.assertLess(artifact['uncompressedBytes'], 30_000_000)
        self.assertEqual(artifact['language'], 'zh-TW')

    def test_uploaded_markdown_dependencies_resolve(self):
        for path in self.skill.rglob('*.md'):
            text = re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", '', path.read_text(),
                          flags=re.M | re.S)
            relative = str(path.relative_to(self.skill))
            for match in FREE['LINK'].finditer(text):
                target = FREE['local_link'](self.skill, relative, match[1])
                if target:
                    self.assertTrue(target.is_file(), relative + ': ' + match[1])

    def test_claude_zip_is_reproducible(self):
        name, receipt = CLAUDE['build'](ROOT, self.output / 'second')
        self.assertEqual(name, self.name)
        self.assertEqual(receipt, self.receipt['artifacts'][self.name])
        self.assertEqual((self.output / 'first' / name).read_bytes(),
                         (self.output / 'second' / name).read_bytes())

    def test_marketplace_rejects_a_source_outside_the_repo(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for rel in [CLAUDE['ENTRY'], CLAUDE['MARKETPLACE']]:
                target = root / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / rel).read_bytes())
            target = root / CLAUDE['MARKETPLACE']
            market = json.loads(target.read_text())
            market['plugins'][0]['source'] = '../other'
            target.write_text(json.dumps(market))
            with self.assertRaisesRegex(ValueError, 'Invalid Claude marketplace Skill source'):
                CLAUDE['verify'](root, {'entries': [], 'supplements': []})


if __name__ == '__main__':
    unittest.main()
