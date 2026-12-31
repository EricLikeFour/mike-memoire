"""Python 3. Exécuter avec python verifier_lecture.py, sans argument.

Démonstration locale dans un répertoire temporaire supprimé à la fin.
Aucun serveur, aucune donnée réelle. Le test compare deux connexions
SQLite ouvertes par le même utilisateur. Il ne teste pas vos droits sur
un autre système. Une erreur inattendue interrompt la démonstration.
"""
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as dossier:
    fichier = Path(dossier) / "demo.db"
    sqlite3.connect(fichier).close()
    creation = "CREATE TABLE test(x)"
    controle = "SELECT count(*) FROM sqlite_master WHERE name='test'"
    with closing(sqlite3.connect(fichier.as_uri() + "?mode=ro", uri=True)) as lecture:
        print("Lecture", lecture.execute("SELECT 1").fetchone())
        try:
            lecture.execute(creation)
        except sqlite3.OperationalError as erreur:
            if "readonly" not in str(erreur).lower():
                raise
            print("Création refusée", erreur)
        else:
            raise RuntimeError("Écriture inattendue en lecture seule")
        if lecture.execute(controle).fetchone() != (0,):
            raise RuntimeError("Table présente après le refus")
    with closing(sqlite3.connect(fichier)) as ecriture:
        ecriture.execute(creation)
        if ecriture.execute(controle).fetchone() != (1,):
            raise RuntimeError("La seconde connexion aurait dû pouvoir écrire")
        print("Création réussie sur la seconde connexion au même fichier.")
