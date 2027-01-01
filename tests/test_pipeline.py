import csv
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from pipeline.core import CATALOG_COLUMNS, normalize_url, normalize_title, parse_date, read_candidates, import_candidates, audit

FIELDS=list(CATALOG_COLUMNS)

class PipelineTests(unittest.TestCase):
    def test_normalize_url_tracking(self):
        self.assertEqual(normalize_url("http://WWW.Example.com/a/?utm_source=x&ref_src=x&id=3#p"),"https://example.com/a?id=3")
        self.assertEqual(normalize_url("file:///a"),"")
        self.assertEqual(normalize_url("https://example.com/a/"),"https://example.com/a")
    def test_dates(self):
        self.assertEqual(parse_date("2026-03-10"),("2026-03-10",1))
        self.assertEqual(parse_date("2026-02-31"),(None,0))
        self.assertEqual(parse_date(""),(None,0))
    def test_title(self):
        self.assertEqual(normalize_title("IA: Formação!"),"ia formacao")
    def test_import_audit_and_preserve_annotations(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            source=p/"source.csv"
            entries=[
                {"ID":"P001","Fonte":"ECO","Título":"Emprego e IA","URL":"https://eco.sapo.pt/a/?utm_source=a","Data de publicação":"2025-01-03","Ano":"2025","Tipo/formato":"Notícia"},
                {"ID":"P002","Fonte":"RTP","Título":"Emprego e IA","URL":"https://rtp.pt/b","Data de publicação":"","Ano":"2025","Tipo/formato":"Áudio","Grupo de estudo/evento":"","Direitos de mineração":"Por confirmar"},
            ]
            with source.open("w",encoding="utf-8",newline="") as fh:
                writer=csv.DictWriter(fh,fieldnames=FIELDS)
                writer.writeheader(); writer.writerows(entries)
            db=p/"db.sqlite"
            result=import_candidates(source,db)
            self.assertEqual(result["linhas_csv"],2)
            with sqlite3.connect(db) as con:
                con.execute("INSERT INTO anotacoes(artigo_id,unidade,anotador,manual_versao,frame_dominante) VALUES ('P001','artigo','human','v1','risco')")
                con.commit()
            import_candidates(source,db)
            with sqlite3.connect(db) as con:
                self.assertEqual(con.execute("SELECT count(*) FROM anotacoes").fetchone()[0],1)
            summary=audit(db,p/"out")
            self.assertEqual(summary["total_candidatas"],2)
            self.assertEqual(summary["datas_completas_em_falta"],1)
            self.assertEqual(summary["datas_confirmadas_por_verificacao_humana"],0)
            self.assertEqual(summary["alertas_por_tipo"]["TITULO_NORMALIZADO_REPETIDO"],2)
            self.assertTrue((p/"out/cobertura_por_ano.csv").exists())
    def test_real_catalog_has_only_nine_columns_and_127_candidates(self):
        csv_path=Path(__file__).resolve().parents[1]/"data/raw/catalogo_candidatos_127.csv"
        with csv_path.open(encoding="utf-8-sig",newline="") as fh:
            self.assertEqual(next(csv.reader(fh)),FIELDS)
        self.assertEqual(len(read_candidates(csv_path)),127)

    def test_extra_columns_are_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            src=Path(d)/"extra.csv"
            with src.open("w",encoding="utf-8",newline="") as f:
                w=csv.writer(f)
                w.writerow(FIELDS+["Grupo de estudo/evento"])
                w.writerow(["P1","RTP","","","Teste","https://rtp.pt/a","","","",""])
            with self.assertRaises(ValueError):
                read_candidates(src)

    def test_duplicate_id_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            src=Path(d)/"bad.csv"
            with src.open("w",encoding="utf-8",newline="") as f:
                w=csv.writer(f); w.writerow(FIELDS)
                for _ in range(2):
                    w.writerow(["P1","RTP","","","Teste","https://rtp.pt/a","","",""])
            with self.assertRaises(ValueError):
                import_candidates(src,Path(d)/"base.sqlite")

if __name__=="__main__":
    unittest.main()
