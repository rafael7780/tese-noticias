"""Testes de extração conservadora de metadados."""
import unittest
from scripts.auditar_links import Meta, ymd, norm

class MetadataTests(unittest.TestCase):
    def test_date(self):
        self.assertEqual(ymd("2026-02-28T15:00:00Z"),"2026-02-28")
        self.assertEqual(ymd("2026-02-31"),"")
    def test_meta(self):
        p=Meta()
        p.feed('<meta property="article:published_time" content="2026-04-04T10:00:00Z"><meta property="og:title" content="Emprego e IA">')
        date, evidence, title=p.values()
        self.assertEqual(date,"2026-04-04")
        self.assertEqual(title,"Emprego e IA")
    def test_modified_date_not_assumed_published(self):
        p=Meta()
        p.feed('<meta property="article:modified_time" content="2026-04-04">')
        self.assertEqual(p.values()[0],"")
    def test_normalize_title(self):
        self.assertEqual(norm("Inteligência Artificial: Emprego!"),"inteligencia artificial emprego")
if __name__=="__main__":
    unittest.main()
