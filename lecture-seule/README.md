# Une IA peut-elle écrire alors qu’on lui a demandé de lire ?

[Les huit messages](Fil-agents.txt) · [Trois schémas à copier en français et en anglais](Schemas-agents-FR-EN.md) · [Script Python](verifier_lecture.py)

## Refaire le test sur sa machine

1. Ouvrez [verifier_lecture.py](verifier_lecture.py), consultez le code et téléchargez le fichier brut.
2. Dans le dossier du fichier, lancez `python verifier_lecture.py` avec Python 3.
3. Vérifiez les trois résultats. La lecture renvoie `(1,)`. La création est refusée en lecture seule. La même création réussit après réouverture du fichier en écriture.

Le script travaille dans un dossier temporaire avec une base SQLite vide et la supprime à la fin. Il ne se connecte à aucun serveur.

## Ce que montre le test

Le paramètre `mode=ro` limite une connexion. Le compte utilisé pour cette démonstration conserve le droit d’ouvrir le fichier en écriture. Ce test local ne mesure pas les droits du compte IBM i de l’incident. La tentative de création a été bloquée en amont.

[Documentation Python sur SQLite](https://docs.python.org/3/library/sqlite3.html#how-to-work-with-sqlite-uris) · [Sous-agents de Claude Code](https://code.claude.com/docs/en/sub-agents) · [Recommandations OWASP](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
