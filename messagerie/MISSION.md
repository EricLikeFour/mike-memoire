# Livraison / Shipping

**Règle • Rule**  
Livraison à 5 € sous 50 € de commande et gratuite dès 50 € inclus. Montants entiers.  
Shipping costs €5 below €50 and is free from €50 inclusive. Whole euros.

**Répartition • Ownership**

- Claude Code → seul auteur de `port.py`, produit la demande, lit le verdict avant de corriger. Only code writer. Requests review and reads the verdict before editing.
- Codex → lit la version demandée, vérifie les cas ci-dessous et rend un rapport. Reviewer only. Checks the requested version and writes a report.
- Humain / Human → décide si le besoin change ou si une tâche est interrompue. Resolves ambiguities and interrupted reviews.

| Commande / Order | Port attendu / Expected fee |
| --- | --- |
| 49 € | 5 € |
| 50 € | 0 € |
| 51 € | 0 € |

**Suivi / Tracking**

1. `inbox/codex/R01.md` → `inbox/claude/R01.md` pour la version initiale / original version.
2. `inbox/codex/R02.md` → `inbox/claude/R02.md` après correction / after correction.

La demande contient l’empreinte de la version. Suspendre les modifications pendant la relecture. Pour un vrai projet, conserver un instantané immuable du code et des tests avec leur identifiant de commit.  
The request pins a version. Freeze edits during review. In real projects, use an immutable snapshot of code and tests identified by commit.
