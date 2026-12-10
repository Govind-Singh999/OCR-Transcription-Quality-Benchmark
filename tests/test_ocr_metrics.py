import unittest
from ocr_metrics import analyze

class Tests(unittest.TestCase):
    def r(self,a,b): return analyze([{'reference':a,'hypothesis':b}])
    def test_exact(self): self.assertEqual(self.r('hello world','hello world')['wer'],0)
    def test_substitution(self): self.assertEqual(self.r('cat','bat')['cer'],1/3)
    def test_insertion(self): self.assertEqual(self.r('a','ab')['character_edits'],1)
    def test_deletion(self): self.assertEqual(self.r('a b','a')['wer'],.5)
    def test_unicode(self): self.assertEqual(self.r('é','e\u0301')['cer'],0)
    def test_empty(self): self.assertIsNone(self.r('','a')['cer'])
    def test_over_one(self): self.assertEqual(self.r('a','bcd')['cer'],3)
    def test_corpus(self): self.assertEqual(analyze([{'reference':'a','hypothesis':'b'},{'reference':'bbb','hypothesis':'bbb'}])['cer'],.25)
    def test_invalid(self):
        with self.assertRaises(ValueError): analyze([{'reference':2,'hypothesis':'a'}])
    def test_bound(self):
        with self.assertRaises(ValueError): self.r('x'*3000,'y'*3000)
