"""Recette sans réseau. Les mutations portent sur des copies temporaires."""
import json, shutil, sqlite3, tempfile, unittest
from pathlib import Path
from contextlib import closing
import mike as m

class TestMemoire(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        for folder in ("coffre","exemples"):
            shutil.copytree(m.ROOT/folder,self.root/folder)
        self.db = self.root/"boutique.db"
        self.path = self.root/"exemples"/"boutique.jsonl"
        self.assertEqual(self.ingest(), (3,3))

    def ingest(self):
        return m.index(self.db,self.root,"boutique")

    def add(self, **kw):
        event = next(m.events(self.root,"boutique"))
        prefix="" if self.path.read_bytes().endswith(b"\n") else "\n"
        with self.path.open("a",encoding="utf-8") as f:
            f.write(prefix+json.dumps({**event,**kw})+"\n")

    def test_double_import(self):
        self.assertEqual(self.ingest(),(0,3))
        self.assertEqual(len(m.search(self.db,"boutique","livraison")),3)

    def test_increment_et_accents(self):
        self.add(id="m4",seq=4,body="Échéance")
        self.assertEqual(self.ingest(),(1,4))
        self.assertEqual(m.search(self.db,"boutique","echeance")[0]["id"],"m4")

    def test_couloir(self):
        self.assertEqual([r["ref"] for r in m.search(self.db,"boutique","livraison","dev")],["D02","D01"])
        self.assertEqual(len(m.search(self.db,"boutique","livraison","recette")),1)

    def test_projets(self):
        second=self.root/"club.db"
        m.index(second,self.root,"club")
        self.assertEqual(m.search(second,"boutique","livraison"),[])
        self.assertEqual(m.search(self.db,"club","livraison"),[])
        with self.assertRaises(ValueError):
            m.index(self.db,self.root,"club")
        self.assertIn("40 €",m.facts(self.root,"club")[1])
        self.assertIn("80 €",m.facts(self.root,"boutique")[1])

    def test_ancienne_decision(self):
        self.assertEqual(m.search(self.db,"boutique","50")[0]["ref"],"D01")
        self.assertEqual(m.facts(self.root,"boutique")[0],"D02")

    def test_deux_actives(self):
        path=self.root/"coffre"/"boutique"/"D01.md"
        path.write_text(path.read_text(encoding="utf8").replace("remplacee","active"),encoding="utf8")
        with self.assertRaises(ValueError):
            m.facts(self.root,"boutique")

    def test_conflit_annule_le_lot(self):
        self.add(id="m9",seq=9,body="provisoire")
        self.add(body="édition incompatible")
        with self.assertRaises(ValueError):
            self.ingest()
        self.assertEqual(m.search(self.db,"boutique","provisoire"),[])

    def test_hors_perimetre(self):
        self.add(project="club")
        with self.assertRaises(ValueError):
            self.ingest()

    def test_fichier_absent(self):
        with self.assertRaises(sqlite3.OperationalError):
            m.search(self.root/"absent.db","boutique","livraison")
        self.assertFalse((self.root/"absent.db").exists())

    def test_reconstruction_et_restauration(self):
        rebuilt=self.root/"neuf.db"
        m.index(rebuilt,self.root,"boutique")
        saved=self.root/"restaure.db"
        with closing(sqlite3.connect(self.db)) as src, closing(sqlite3.connect(saved)) as dst:
            src.backup(dst)
            self.assertEqual(dst.execute("PRAGMA integrity_check").fetchone()[0],"ok")
        for db in (rebuilt,saved):
            self.assertEqual(m.search(db,"boutique","livraison"),m.search(self.db,"boutique","livraison"))

if __name__=="__main__":
    unittest.main(verbosity=2)

