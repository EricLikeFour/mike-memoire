"""Atelier Mike V4. Fichiers fictifs uniquement. Python 3.10+ avec SQLite FTS5."""
import argparse, datetime as dt, json, os, re, sqlite3, sys
from pathlib import Path
from contextlib import closing

ROOT = Path(__file__).resolve().parent
PROJECTS = ("boutique", "club")
LANES = ("dev", "recette")
NOTES = ("REPRISE", "D01", "D02", "T01")
FIELDS = "project lane agent account thread id seq date role ref body".split()

def path_for(root, project, name):
    if project not in PROJECTS or name not in NOTES:
        raise ValueError("Note hors manifeste")
    p = root / "coffre" / project / (name + ".md")
    if p.resolve() != p.absolute():
        raise ValueError("Lien ou redirection de fichier refusé")
    return p

def facts(root, project):
    """Sous-ensemble volontairement strict des propriétés de nos exemples."""
    notes = {}
    for name in NOTES:
        text = path_for(root, project, name).read_text(encoding="utf-8-sig")
        first, meta, body = text.split("---\n", 2)
        pairs = [line.split(": ", 1) for line in meta.strip().splitlines()]
        props = dict(pairs)
        if first or len(props) != len(pairs) or props["projet"] != project:
            raise ValueError("En-tête incohérent")
        notes[name] = (props, body)
    choice = notes["REPRISE"][0]["decision"]
    active = [k for k in ("D01","D02") if notes[k][0]["statut"] == "active"]
    if active != [choice] or any(notes[k][0]["statut"] not in ("active","remplacee")
                                  for k in ("D01","D02")):
        raise ValueError("Décision ambiguë ou reprise incohérente. Consulter le pilote.")
    return choice, notes[choice][1]

def events(root, project):
    path = root / "exemples" / (project + ".jsonl")
    if path.resolve() != path.absolute():
        raise ValueError("Chemin redirigé")
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        e = json.loads(line)
        if set(e) != set(FIELDS) or e["project"] != project:
            raise ValueError("Schéma ou projet incorrect")
        if e["lane"] not in LANES or e["agent"] not in ("claude","codex") or \
           e["role"] not in ("user","assistant") or e["ref"] not in NOTES:
            raise ValueError("Provenance non reconnue")
        if type(e["seq"]) is not int or e["seq"] < 1:
            raise ValueError("Ordre invalide")
        for k in ("account","thread","id"):
            if not re.fullmatch(r"[a-z0-9-]{1,48}", e[k]):
                raise ValueError("Identifiant invalide")
        if not e["date"].endswith("Z") or not e["body"].strip():
            raise ValueError("Horodatage ou texte manquant")
        dt.datetime.fromisoformat(e["date"][:-1]+"+00:00")
        yield e

def index(db, root, project):
    """Un seul processus importe. Un conflit annule le lot entier."""
    if project not in PROJECTS or db.is_symlink():
        raise ValueError("Destination non admise")
    facts(root, project)
    db.parent.mkdir(exist_ok=True, parents=True, mode=0o700)
    with closing(sqlite3.connect(db)) as c, c:
        c.execute("BEGIN IMMEDIATE")
        c.execute("""CREATE TABLE IF NOT EXISTS messages(
          project TEXT, lane TEXT, agent TEXT, account TEXT, thread TEXT,
          id TEXT, seq INTEGER, date TEXT, role TEXT, ref TEXT, body TEXT,
          UNIQUE(project,agent,account,thread,id))""")
        c.execute("""CREATE VIRTUAL TABLE IF NOT EXISTS recherche USING fts5(
          body, content='messages', content_rowid='rowid',
          tokenize='unicode61 remove_diacritics 2')""")
        if c.execute("SELECT 1 FROM messages WHERE project<>?",(project,)).fetchone():
            raise ValueError("Base réservée à un autre projet")
        count = 0
        for e in events(root, project):
            row = tuple(e[k] for k in FIELDS)
            existing = c.execute("""SELECT * FROM messages WHERE project=? AND
              agent=? AND account=? AND thread=? AND id=?""",
              tuple(e[k] for k in ("project","agent","account","thread","id"))).fetchone()
            if existing is not None:
                if existing != row:
                    raise ValueError("Même clé, contenu différent. Import annulé.")
                continue
            cur = c.execute("INSERT INTO messages VALUES(?,?,?,?,?,?,?,?,?,?,?)",row)
            c.execute("INSERT INTO recherche(rowid,body) VALUES(?,?)",(cur.lastrowid,e["body"]))
            count += 1
        c.execute("INSERT INTO recherche(recherche,rank) VALUES('integrity-check',1)")
        return count, c.execute("SELECT count(*) FROM messages").fetchone()[0]

def search(db, project, term, lane=None):
    if project not in PROJECTS or lane not in (None,*LANES) or not term.strip():
        raise ValueError("Recherche invalide")
    phrase = '"' + term.replace('"','""') + '"'
    with closing(sqlite3.connect(db.resolve().as_uri()+"?mode=ro",uri=True)) as c:
        c.row_factory = sqlite3.Row
        rows = c.execute("""SELECT m.* FROM recherche JOIN messages m
          ON m.rowid=recherche.rowid WHERE recherche MATCH ? AND m.project=?
          AND (? IS NULL OR m.lane=?) ORDER BY m.date DESC,m.seq DESC,m.rowid DESC
          LIMIT 5""",(phrase,project,lane,lane))
        return [dict(row) for row in rows]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["index","chercher","regle"])
    parser.add_argument("projet",choices=PROJECTS)
    parser.add_argument("mot",nargs="?")
    parser.add_argument("--couloir",choices=LANES)
    parser.add_argument("--local",type=Path,default=Path.home()/".mike-v4-demo")
    a = parser.parse_args()
    if a.action == "chercher" and not a.mot:
        parser.error("Indiquer un mot ou groupe de mots.")
    if a.action != "chercher" and (a.mot or a.couloir):
        parser.error("Mot et couloir réservés à chercher.")
    db = a.local.resolve() / (a.projet + ".sqlite3")
    if ROOT in db.parents:
        parser.error("Choisir un répertoire local hors du kit.")
    if a.action == "index":
        added,total = index(db,ROOT,a.projet)
        print(f"{a.projet} : {added} ajout(s), {total} message(s)")
    else:
        choice,body = facts(ROOT,a.projet)
        if a.action == "chercher":
            rows = search(db,a.projet,a.mot,a.couloir)
            print(f"HISTORIQUE | {len(rows)} résultat(s) affiché(s), sans autorité")
            for row in rows:
                print(json.dumps(row,ensure_ascii=False))
        print(f"DÉCISION | {a.projet}/{choice}.md\n{body.strip()}")

if __name__ == "__main__":
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if os.name == "posix":
        os.umask(0o077)
    try:
        main()
    except (OSError,ValueError,KeyError,AttributeError,TypeError,sqlite3.Error) as error:
        sys.exit(f"Arrêt : {error}")

