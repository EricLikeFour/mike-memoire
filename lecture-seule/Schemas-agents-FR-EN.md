# Trois schémas à copier • Three diagrams to copy

## 1 · Qui agit et quand ? / Who acts and when?

```text
Agent principal
├─ organise la mission
└─ délègue la relecture
   ↓
Sous-agent
├─ utilise ses outils
└─ rend son rapport
```

Description — L’agent principal confie la relecture à un autre agent IA. Le sous-agent peut utiliser ses outils avant de rendre son rapport.

```text
Main agent
├─ plans the task
└─ delegates the review
   ↓
Subagent
├─ uses its tools
└─ reports back
```

Alt text — The main agent assigns the review to another AI agent. The subagent can use tools before reporting back.

[Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)

## 2 · Les refus observés / What was blocked

```text
Création de la variable
└─ Le contrôle automatique bloque.

Commande d’affichage
└─ Le serveur ODBC refuse.
```

Description — Le contrôle automatique a empêché la création d’une variable. Le serveur ODBC a refusé séparément une commande d’affichage. Le second refus ne prouve rien sur les droits de création.

```text
Variable creation
└─ Blocked by an automatic check

Display command
└─ Denied by the ODBC server
```

Alt text — An automatic check blocked a variable creation attempt. The ODBC server denied a separate display command. The second refusal does not establish whether the database would have allowed the first operation.

## 3 · Architecture proposée / Proposed design

```text
Base de données
↓ Lecture seule imposée par le serveur
Agent principal
↓ Extrait limité aux données utiles
Sous-agent sans accès à la base
```

Description — Le serveur limite le compte de l’agent principal à la lecture des données nécessaires. Le sous-agent ne reçoit qu’un extrait, sans identifiants ni outil donnant accès à la base.

```text
Database
↓ Server enforces read-only access
Main agent
↓ Only the required data
Subagent with no database access
```

Alt text — The server restricts the main agent's account to reading the required data. The subagent receives a limited extract and has neither credentials nor tools to access the database.

[OWASP — Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
