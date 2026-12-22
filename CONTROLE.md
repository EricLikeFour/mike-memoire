---
title: Le piège des 100 euros
tags: [exemple, controle]
---

# Le piège des 100 €

Exemple fictif. L’écart correspond au montant de la copie moins celui de la source.

| Ligne | Source | Copie | Écart |
| --- | ---: | ---: | ---: |
| A | 40 € | 50 € | +10 € |
| B | 60 € | 50 € | −10 € |
| **Total** | **100 €** | **100 €** | **0 €** |

Le premier essai échoue. Chaque ligne doit exister une seule fois de chaque côté et présenter un écart nul. Ici, le total masque deux erreurs.

## Essai 2

Gardez le premier tableau. Dupliquez-le ici et corrigez la colonne « Copie ». Recalculez chaque écart, puis actualisez [la fiche de reprise](REPRISE.md).

Pour pousser le test, remplacez l’identifiant B par A sans toucher aux montants. Quelle erreur le contrôle des totaux laisserait-il encore passer ?
