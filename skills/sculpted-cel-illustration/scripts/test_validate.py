#!/usr/bin/env python3
import shutil
import tempfile
import unittest
from pathlib import Path
from validate import validate

ROOT = Path(__file__).resolve().parents[1]

class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / ROOT.name
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns('__pycache__'))
        self.skill = self.root / 'SKILL.md'

    def replace(self, old, new):
        self.skill.write_text(self.skill.read_text().replace(old,new,1), encoding='utf-8')

    def test_valid(self): self.assertEqual(validate(self.root), [])
    def test_wrong_name(self):
        self.replace('name: sculpted-cel-illustration','name: another-name')
        self.assertIn('Name must match folder',validate(self.root))
    def test_invalid_name(self):
        self.replace('name: sculpted-cel-illustration','name: Bad--Name')
        self.assertIn('Invalid skill name',validate(self.root))
    def test_missing_frontmatter(self):
        self.replace('---\n','')
        self.assertTrue(validate(self.root))
    def test_description_limit(self):
        self.replace('description: ','description: ' + 'x'*1025)
        self.assertIn('Invalid description',validate(self.root))
    def test_missing_reference(self):
        (self.root/'references/visual-review.md').unlink()
        self.assertTrue(any('Missing or unsafe' in e for e in validate(self.root)))
    def test_unsafe_reference(self):
        self.replace('references/visual-review.md','../../outside.md')
        self.assertTrue(any('Missing or unsafe' in e for e in validate(self.root)))
    def test_ui_invocation(self):
        p = self.root/'agents/openai.yaml'
        p.write_text(p.read_text().replace('$sculpted-cel-illustration','$wrong'), encoding='utf-8')
        self.assertIn('UI invocation mismatch',validate(self.root))
    def test_metadata_type(self):
        self.replace('version: "1.0.0"','version: 1')
        self.assertTrue(any('Metadata must map' in e for e in validate(self.root)))

if __name__ == '__main__': unittest.main(verbosity=2)
