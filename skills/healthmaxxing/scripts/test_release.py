"""Offline release checks. No external calls."""
import unittest, re
from pathlib import Path
from screen import scan
root=Path(__file__).resolve().parents[1]
refs=root/'references'
class Release(unittest.TestCase):
    def test_links(self):
        main=(root/'SKILL.md').read_text()
        linked=set(re.findall(r'\((references/[a-z_]+\.md)\)',main))
        self.assertEqual(linked,{str(p.relative_to(root)) for p in refs.glob('*.md')})
    def test_last_block(self):
        ids=[int(n) for f in 'water drinks foods kitchen contact evidence'.split()
             for n in re.findall(r'^- (\d+)\.',(refs/(f+'.md')).read_text(),re.M)]
        self.assertEqual(ids,list(range(536,736)))
    def test_leads(self):
        for name in ['huile de tournesol','Sunflower oil','SOYBEAN OIL','huile de  tournesol','sunflower\noil']:
            self.assertIn('OIL',scan(name))
        for name in ['E 330','acide citrique','xanthan gum']:
            self.assertIn('ADD',scan(name))
        for name in ['sunflower seeds','soja','e3300','walnuts','graines de tournesol']:
            self.assertEqual(scan(name),{})
    def test_private_boundary(self):
        for f in root.rglob('*'):
            if f.is_file():
                self.assertNotIn(f.suffix.lower(),('.mp4','.pptx','.pdf','.jpg'))
                if f.suffix in ('.md','.json'):
                    self.assertNotIn('page_',f.read_text())
                    self.assertNotIn('chatgpt.com/skills?',f.read_text())
    def test_version(self):
        self.assertIn('license: MIT',(root/'SKILL.md').read_text())
        self.assertTrue((root/'LICENSE').read_text().startswith('MIT License'))
        self.assertIn('1.0',(refs/'feedback.md').read_text())
if __name__=='__main__': unittest.main()
