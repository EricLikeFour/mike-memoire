# Utiliser Claude Code pour analyser des données et programmer

**Windows 11 · PowerShell · Guide pratique pour débutants**

[**Télécharger l’atelier complet**](https://github.com/EricLikeFour/mike-memoire/raw/refs/heads/main/claude-code/Atelier-Claude-Code.zip) · [Lire le PDF de 18 pages](./Guide-Claude-Code.pdf) · [Version interactive](./Guide-Claude-Code.html)

Le ZIP contient le guide en PDF et en Markdown, les fichiers de départ et le corrigé. Faites un clic droit sur le ZIP, choisissez **Extraire tout**, puis ouvrez le dossier **atelier**. Le dossier **corrige** est à consulter après les essais.

Pour utiliser la version interactive hors ligne, ouvrez le fichier HTML sur GitHub puis cliquez sur la flèche **Download raw file**. Ouvrez ensuite le fichier téléchargé dans votre navigateur. À la page 6, cochez les tickets pour vérifier l’effet du zéro et des durées manquantes.

## Sommaire

- [01 · Utiliser Claude Code pour analyser des données et programmer](#p01)
- [02 · Comprendre le rôle de chaque outil](#p02)
- [03 · Installer Claude Code sous Windows](#p03)
- [04 · Préparer les fichiers de travail](#p04)
- [05 · Se connecter et lire un projet](#p05)
- [06 · Établir un résultat vérifiable](#p06)
- [07 · Lire un besoin avant de faire écrire du code](#p07)
- [08 · Exécuter le programme de départ](#p08)
- [09 · Mesurer ce qui fonctionne avant de modifier](#p09)
- [10 · Demander une modification limitée](#p10)
- [11 · Comprendre le changement proposé](#p11)
- [12 · Contrôler le résultat et revenir en arrière](#p12)
- [13 · Passer de l’exercice à une nouvelle demande](#p13)
- [14 · Conserver les règles et reprendre le travail](#p14)
- [15 · Choisir ce que Claude peut faire](#p15)
- [16 · Analyser un document ou un projet existant](#p16)
- [17 · Identifier un problème au bon endroit](#p17)
- [18 · Documentation et conditions de l’exercice](#p18)

<a id="p01"></a>

## 01 · Prise en main

Ce guide vous accompagne de l’installation de Claude Code jusqu’à la vérification d’une modification dans un programme. Vous pouvez commencer sans savoir programmer.

### Deux parcours sur un même dossier

Vous travaillez sur six demandes adressées à un service d’assistance. Vous devez établir le délai moyen de résolution, expliquer quelles demandes entrent dans le calcul et faire ajouter ce résultat à un rapport. Les données sont fictives.

**[Analyse · pages 02 - 07](#p02)**  
Installez Claude Code, ouvrez le dossier et vérifiez le calcul à la main. Aucun langage à apprendre.

**[Développement · pages 08 - 12](#p08)**  
Lisez le programme existant, demandez une modification limitée et vérifiez le résultat avec Python.

**[Autonomie · pages 13 - 18](#p13)**  
Préparez la prochaine session, adaptez la méthode à un projet réel et résolvez les problèmes courants.

L’archive d’exercice contient les données, le programme de départ, six contrôles et une solution expliquée à la page 11. Les commandes et les demandes à copier sont distinguées à chaque étape.

> **Point de départ**
>
> Gardez l’archive intacte. Travaillez sur la copie extraite dans un nouveau dossier. Vous pourrez alors revenir au point de départ.

Utilisez uniquement des données d’exercice. Même quand les fichiers sont sur votre ordinateur, les extraits lus peuvent être transmis au service configuré. Les précautions pour un projet réel figurent page 15.

Mike   /   Édition du 1er janvier 2027   /   Les parcours du sommaire et les sources sont cliquables.

<a id="p02"></a>

## 02 · Comprendre le rôle de chaque outil

Dans cet article, vous utilisez **Claude Code dans le terminal**. Le navigateur sert notamment à vous identifier. La suite du travail se déroule dans le dossier du projet, sur votre ordinateur.

Dans le chat, vous décrivez souvent votre problème et vous copiez les extraits utiles. Ici, vous désignez les fichiers dans lesquels chercher. Une instruction peut aboutir à une modification de fichier qui subsiste quand vous fermez la conversation.

### Où faut-il écrire ?

Le terminal est la fenêtre qui accueille vos commandes. Sur Windows, PowerShell est le programme qui les interprète. Quand vous lancez Claude Code, il prend la main dans cette même fenêtre. Le texte que vous saisissez change alors de destinataire.

| Ce que vous voyez | Ce que vous écrivez | Ce qui se passe |
| --- | --- | --- |
| Une ligne qui commence par PS et finit par > | Get-Location | PowerShell affiche le dossier courant. |
| La zone de saisie de Claude Code | Explique le fichier bilan.py. | Claude peut demander à lire le fichier. |
| La même zone de saisie | /help | Claude Code affiche ses commandes. |
| Une demande d’autorisation | Un choix dans le menu | Vous acceptez ou refusez une action précise. |

Un **dossier courant** est le dossier dans lequel la commande travaille. Un **fichier** est un document de ce dossier. Son extension renseigne sur son contenu. Par exemple, `.csv` désigne ici un tableau de données et `.py` du code Python.

### Ce que fait Claude quand vous lui posez une question

Claude peut lire des fichiers, proposer une modification et utiliser des outils pour l’appliquer. Python exécutera ensuite le programme. Dans cet atelier, vous déclenchez vous-même les vérifications, ce qui vous donne une preuve indépendante de la réponse.

> **Convention de lecture**
>
> Copiez uniquement le contenu des encadrés PowerShell ou des demandes à Claude. Les encadrés « Résultat » et « Code à lire » expliquent ce que vous devez reconnaître.

<a id="p03"></a>

## 03 · Installer Claude Code sous Windows

Il vous faut une connexion Internet, un PC Windows 11 (x64 ou ARM64, au moins 4 Go de mémoire vive) et un accès à Claude Code. Par exemple, utilisez votre abonnement Pro ou Max, ou un accès fourni par votre organisation. Un compte Console avec facturation API suit un autre circuit. Vérifiez le type d’accès prévu avant toute souscription.

### 1. Ouvrir PowerShell

Ouvrez le menu Démarrer, tapez **PowerShell** et ouvrez l’application en mode normal. Dans les blocs qui suivent, copiez une commande à la fois, collez-la avec `Ctrl + V` ou un clic droit, puis appuyez sur Entrée. Attendez le retour de la ligne `PS … >`.

**PowerShell**

```powershell
claude --version
```

Si un numéro de version de Claude Code apparaît, l’installation est déjà faite. Passez à la page suivante. Si la commande est inconnue, vérifiez WinGet, le gestionnaire d’applications de Windows.

**PowerShell**

```powershell
winget --version
```

### 2. Installer avec WinGet

**PowerShell**

```powershell
winget install --id Anthropic.ClaudeCode --exact
```

Vérifiez que le paquet affiché est bien `Anthropic.ClaudeCode`. Lisez les éventuelles demandes de Windows. Si le poste est administré et que l’installation est refusée, passez par votre support. Fermez puis rouvrez PowerShell et répétez `claude --version`.

> **Si WinGet manque**
>
> La documentation de démarrage d’Anthropic présente aussi un installateur Windows. Utilisez une seule méthode. Avec WinGet, la mise à jour se fait ensuite avec `winget upgrade --id Anthropic.ClaudeCode --exact`.

Le parcours ne nécessite ni éditeur spécial, ni dépôt Git, ni installation de Node.js. Git for Windows reste utile pour les projets qui emploient Git et Bash. Python sera ajouté seulement pour le second parcours.

Sources · [01 · Démarrage rapide](https://code.claude.com/docs/fr/quickstart) · [02 · Configuration](https://code.claude.com/docs/fr/setup) · [10 · Microsoft · WinGet](https://learn.microsoft.com/fr-fr/windows/package-manager/winget/install)

<a id="p04"></a>

## 04 · Préparer les fichiers de travail

Enregistrez **Atelier-Claude-Code.zip**. Dans l’Explorateur de fichiers, faites un clic droit sur l’archive, choisissez **Extraire tout**, sélectionnez un dossier neuf et ouvrez le résultat. Évitez les dossiers qui contiennent déjà du code ou des documents de travail.

Ouvrez le sous-dossier **atelier**. Le dossier voisin **corrige** contient une solution de référence. Laissez-le fermé pour le moment.

| Fichier dans atelier | Rôle dans l’exercice |
| --- | --- |
| tickets.csv | Les six tickets. Chaque ligne représente une demande. |
| regles.md | Les règles du calcul et la forme attendue du résultat. |
| CLAUDE.md | Les consignes que Claude Code reçoit pour ce projet. |
| bilan.py | Le programme à comprendre puis à modifier. |
| verifier.py | Les six contrôles qui permettront de juger la modification. |

### Ouvrir PowerShell au bon endroit

Dans la fenêtre de l’Explorateur qui affiche ces cinq fichiers, cliquez dans la barre d’adresse en haut, ou tapez `Alt + D`. Remplacez le chemin affiché par le mot `powershell` puis appuyez sur Entrée. Dans la nouvelle fenêtre, exécutez ces deux commandes séparément.

**PowerShell**

```powershell
Get-Location
```

**PowerShell**

```powershell
Get-ChildItem -Name
```

La première commande affiche un chemin qui se termine par `atelier`. La seconde doit afficher les cinq noms du tableau. Si vous voyez `atelier` et `corrige` dans la liste, vous êtes un niveau trop haut.

**PowerShell**

```powershell
Set-Location -LiteralPath ".\atelier"
```

Utilisez cette dernière commande uniquement depuis le dossier parent. Refaites les deux contrôles. Pour voir les extensions dans l’Explorateur, allez dans Afficher, puis Afficher et Extensions de noms de fichiers.

<a id="p05"></a>

## 05 · Se connecter et lire un projet

Avant de lancer Claude Code, ouvrez `CLAUDE.md` et `regles.md` par clic droit, puis Ouvrir avec et Bloc-notes pour prendre connaissance des instructions. Les fichiers Markdown, reconnaissables à `.md`, sont du texte lisible sans logiciel spécialisé.

### 1. Lancer une session consacrée à la lecture

**PowerShell**

```powershell
claude --permission-mode default --tools "Read"
```

La commande habituelle est `claude`. Ici, `--permission-mode default` choisit le mode manuel. L’option `--tools "Read"` limite les outils intégrés de cette session à la lecture des fichiers nommés. Vous n’avez pas à retenir ces options pour faire l’exercice.

### 2. Vérifier le compte et le dossier

Si Claude Code propose une connexion, choisissez l’accès prévu et suivez le parcours officiel dans le navigateur. Revenez au terminal une fois la connexion terminée. Si une clé API vous est proposée alors que vous comptez utiliser un abonnement, vérifiez le mode de facturation avant de poursuivre.

Une demande de confiance peut apparaître. Vérifiez que le chemin correspond au dossier `atelier` que vous venez d’inspecter. En cas de doute, quittez. Le chemin, le compte et les menus peuvent apparaître dans un ordre différent selon la version.

**Dans Claude Code**

```text
/status
```

Vérifiez le compte et la connexion. Fermez le panneau selon les indications affichées, puis saisissez votre première demande dans Claude Code.

**Demande à Claude Code**

> Lis CLAUDE.md et regles.md dans le dossier courant. Explique en français ce que je dois calculer et quel cas particulier je dois surveiller. Cite la phrase qui le justifie. Arrête-toi après cette explication.

> **Résultat à reconnaître**
>
> Claude doit signaler que zéro minute compte pour une mesure. S’il ne trouve pas les fichiers, revenez à PowerShell avec /exit et contrôlez le dossier.

Sources · [01 · Démarrage rapide](https://code.claude.com/docs/fr/quickstart) · [03 · Référence du terminal](https://code.claude.com/docs/fr/cli-reference) · [04 · Modes de permission](https://code.claude.com/docs/fr/permission-modes) · [05 · Sécurité](https://code.claude.com/docs/fr/security)

<a id="p06"></a>

## 06 · Établir un résultat vérifiable

Un ticket est une demande d’assistance. Sa durée de résolution n’est connue qu’à la clôture. Un ticket traité immédiatement a bien une durée mesurée, égale à zéro. Un ticket encore ouvert ne fournit aucune mesure utilisable.

**Demande à Claude Code**

> Lis tickets.csv et regles.md. Sans modifier les fichiers, indique les tickets retenus et exclus avec leur motif. Donne ensuite le total des minutes, le nombre de tickets retenus et la division. Signale toute ligne qui empêche de conclure.

| Ticket | Canal | État | Minutes | Traitement |
| --- | --- | --- | --- | --- |
| 101 | mail | clos | 0 | Inclus, résolution immédiate |
| 102 | web | ouvert | vide | Exclu, durée inconnue |
| 103 | mail | clos | 15 | Inclus |
| 104 | web | clos | 45 | Inclus |
| 105 | mail | ouvert | vide | Exclu, durée inconnue |
| 106 | web | clos | 60 | Inclus |

**(0 + 15 + 45 + 60) / 4 = 30 minutes**

Vérifiez les numéros avant de regarder la moyenne. En supprimant le zéro, on divise 120 par 3 et on obtient 40 minutes. En prenant aussi les deux tickets ouverts pour des résolutions immédiates, on divise 120 par 6 et on obtient 20 minutes. Le total est le même dans les trois calculs.

### Si Claude a trouvé une autre valeur

**Demande à Claude Code**

> Reprends ta liste ligne par ligne. Pour les tickets 101 et 102, cite la valeur brute de minutes et l’état. Lequel fournit une durée connue ? Refais ensuite le calcul sans changer le fichier.

Ces données sont des exemples préparés pour l’exercice. La formulation de la réponse peut varier. Les quatre identifiants, les 120 minutes et le diviseur 4 sont vos points de contrôle.

<a id="p07"></a>

## 07 · Lire un besoin avant de faire écrire du code

L’analyse fonctionnelle décrit ce que l’utilisateur doit obtenir. L’analyse du code décrit ce que fait déjà le programme. Poursuivez dans la session de lecture de la page 5.

**Demande à Claude Code**

> Lis regles.md et bilan.py. Fais un tableau en trois colonnes. Pour chaque règle, indique ce que le programme fait déjà, ce qui manque et le passage du code qui le montre. Propose un plan en trois étapes au maximum. Ne modifie rien.

### Comment lire le diagnostic

Ouvrez `bilan.py` avec le Bloc-notes. Une fonction est une partie du programme qui porte un nom et accomplit un travail précis. Repérez ces deux noms.

| Élément du programme | Interprétation et décision |
| --- | --- |
| lire_tickets() | Lit le fichier voisin du programme et renvoie ses lignes. La lecture fonctionne déjà. |
| lignes_bilan(tickets) | Sélectionne les tickets clos et prépare les deux compteurs. C’est ici que manque la moyenne. |
| print(ligne) | Affiche chaque ligne du bilan. Il pourra afficher une troisième ligne sans modification. |

### Le cahier des charges minimal

Conserver les deux compteurs. Ajouter une troisième ligne donnant la moyenne des tickets clos avec une décimale. Compter une résolution à zéro. Si aucun ticket n’est clos, afficher `n.d.` pour « non disponible ». Le fichier de données et les tests restent inchangés.

> **Pour terminer ici**
>
> Vous avez un calcul vérifié, un diagnostic et une demande de développement. Copiez-les dans votre note de travail. Tapez /exit dans Claude Code pour retrouver PowerShell. Vous pouvez reprendre directement au chapitre suivant.

**Dans Claude Code**

```text
/exit
```

<a id="p08"></a>

## 08 · Exécuter le programme de départ

Pour continuer, vérifiez que vous voyez de nouveau la ligne `PS … >` et que vous êtes dans `atelier`. Python est le logiciel qui lit et exécute les fichiers `.py`. Il ne sert pas à installer Claude Code.

### 1. Vérifier si Python est disponible

**PowerShell**

```powershell
python --version
```

Si le terminal affiche Python 3.10 ou plus récent, passez au point 2. Si Windows ouvre le Microsoft Store ou si la commande est inconnue, essayez `py --version`. Si cette commande donne une version compatible, remplacez `python` par `py` dans les commandes du guide.

Si aucun des deux ne fonctionne, ouvrez la page officielle de Python pour Windows indiquée dans les sources. Téléchargez le gestionnaire **Python install manager** de la Python Software Foundation, lancez le fichier et suivez l’installation. Rouvrez PowerShell dans `atelier`. Si le gestionnaire n’a installé aucun interpréteur, demandez-lui une version pour l’exercice.

**PowerShell**

```powershell
pymanager install 3.13
```

Vérifiez à nouveau `python --version`. Si un autre Python est déjà géré par votre entreprise, demandez quelle commande employer. Il est inutile de désinstaller une version existante.

### 2. Lancer le bilan

**PowerShell**

```powershell
python bilan.py
```

**Résultat**

```text
Tickets clos = 4
Tickets ouverts = 2
```

Ces deux lignes établissent votre point de départ. Le programme sait compter les tickets mais il ne produit encore aucune moyenne. Python fournit déjà toutes les bibliothèques nécessaires.

Sources · [11 · Python sous Windows](https://docs.python.org/fr/3/using/windows.html) · [12 · Téléchargements Python](https://www.python.org/downloads/windows/)

<a id="p09"></a>

## 09 · Mesurer ce qui fonctionne avant de modifier

Un test automatique fournit des données au programme et compare la réponse à une valeur attendue. Il ne vous demande pas de croire l’explication de la personne ou de l’agent qui a écrit le code.

**PowerShell**

```powershell
python -B verifier.py
```

L’option `-B` évite à Python d’écrire ses fichiers de cache. Vous verrez deux lignes `OK`, puis quatre lignes `ECHEC` mentionnant une ligne absente. La dernière ligne du rapport donne le bilan.

**Résultat**

```text
2/6 contrôles réussis
```

| Contrôle | Résultat exigé | Départ |
| --- | --- | --- |
| Compteur des tickets clos | 4 | OK |
| Compteur des tickets ouverts | 2 | OK |
| Moyenne des quatre durées | 30.0 min | Échec |
| Un ticket clos à zéro minute | 0.0 min | Échec |
| Aucun ticket clos | n.d. | Échec |
| Durées de 10, 10 et 12 minutes | 10.7 min | Échec |

Les trois derniers cas utilisent de petits jeux de données préparés en mémoire par le vérificateur. Ils ne modifient pas le CSV. Le cas à 10.7 vérifie que le programme arrondit la valeur au lieu de simplement couper les décimales.

> **Pourquoi conserver les échecs ?**
>
> Ces quatre échecs rendent la fonction manquante observable. Si vous obtenez déjà 6/6, vérifiez que vous n’êtes pas dans le corrigé. Si les deux compteurs échouent, repartez de l’archive intacte avant de continuer.

Le programme renvoie le code de sortie 1 si un contrôle échoue, 0 si tous réussissent. Dans PowerShell, tapez $LASTEXITCODE juste après le vérificateur pour le constater.

<a id="p10"></a>

## 10 · Demander une modification limitée

Vous allez lancer une nouvelle conversation dans le même dossier. Vous donnez à Claude Code deux outils intégrés, la lecture et la modification des fichiers existants. La fonction à modifier et les résultats attendus sont déjà identifiés.

**PowerShell**

```powershell
claude --permission-mode default --tools "Read,Edit"
```

### 1. Faire relire les règles et demander un plan

**Demande à Claude Code**

> Lis CLAUDE.md, regles.md, bilan.py et verifier.py. Explique comment ajouter la moyenne en conservant les deux compteurs. Précise le traitement de zéro et du cas sans ticket clos. Réponds avec un plan, puis attends mon accord.

Vous devez retrouver trois opérations. Sélectionner les tickets clos, additionner leurs minutes puis diviser par le nombre de tickets clos quand il y en a. Si le plan prévoit de modifier les tests ou le tableau de données, demandez une correction du plan.

### 2. Autoriser le changement voulu

**Demande à Claude Code**

> Modifie uniquement la fonction lignes_bilan de bilan.py. Conserve les compteurs. Ajoute la troisième ligne définie dans regles.md. N’installe rien et ne change aucun autre fichier. Résume les lignes modifiées. Je lancerai les contrôles moi-même.

Si un aperçu de modification apparaît, vérifiez le nom du fichier et le texte retiré ou ajouté. Une ligne précédée de − disparaît. Une ligne précédée de + est ajoutée. Limitez votre accord à cette opération. Si une autre action est proposée, refusez-la et demandez-en la raison.

> **Quand l’interface diffère**
>
> Des règles déjà configurées peuvent autoriser des actions sans nouvelle question. Contrôlez le fichier après l’édition. Si l’outil Edit manque, vérifiez que vous avez quitté la session de lecture et lancé la commande de cette page.

Sources · [03 · Référence du terminal](https://code.claude.com/docs/fr/cli-reference) · [04 · Modes de permission](https://code.claude.com/docs/fr/permission-modes) · [05 · Sécurité](https://code.claude.com/docs/fr/security)

<a id="p11"></a>

## 11 · Comprendre le changement proposé

Ouvrez `bilan.py` avec le Bloc-notes. Cherchez `def lignes_bilan`. Le corrigé fourni utilise le code suivant. Claude peut organiser son calcul autrement. Comparez surtout son comportement aux règles.

**Code à lire**

```python
def lignes_bilan(tickets):
    clos = [t for t in tickets if t["etat"] == "clos"]
    if clos:
        total = sum(int(t["minutes"]) for t in clos)
        delai = f"{total / len(clos):.1f} min"
    else:
        delai = "n.d."
    return [
        f"Tickets clos = {len(clos)}",
        f"Tickets ouverts = {len(tickets) - len(clos)}",
        f"Délai moyen = {delai}",
    ]
```

### Lire la fonction ligne par ligne

1. **clos** contient les tickets dont l’état vaut `clos`. Le programme sélectionne selon leur état, ce qui inclut la durée zéro.
2. **if clos** demande s’il existe au moins un ticket clos. Sans ticket clos, le programme passe à `else` et évite une division par zéro.
3. **int** convertit les minutes lues comme du texte en nombres. **sum** les additionne. **len** compte les tickets retenus.
4. **.1f** affiche une décimale. Le point de `30.0` est le séparateur choisi pour cet exercice afin de rendre la comparaison automatique explicite.
5. **return** renvoie les trois lignes à la partie qui les affiche. Le vérificateur appelle la même fonction directement.

> **Une question utile à poser**
>
> Si vous hésitez sur une ligne, copiez la demande ci-dessous dans la conversation encore ouverte.

**Demande à Claude Code**

> Suis le trajet des tickets 101 et 102 dans cette fonction. Montre à quelle instruction chacun est retenu ou écarté et explique pourquoi. Ne modifie rien.

Lorsque la modification est terminée, tapez `/exit` dans Claude Code. Vérifiez le retour de la ligne PowerShell.

<a id="p12"></a>

## 12 · Contrôler le résultat et revenir en arrière

Exécutez le rapport puis les six tests depuis `atelier`. Le premier contrôle ce que voit le lecteur. Les seconds exercent aussi des situations absentes du fichier de départ.

**PowerShell**

```powershell
python bilan.py
```

**Résultat**

```text
Tickets clos = 4
Tickets ouverts = 2
Délai moyen = 30.0 min
```

**PowerShell**

```powershell
python -B verifier.py
```

**Résultat**

```text
OK     tickets clos
OK     tickets ouverts
OK     moyenne des quatre
OK     résolution immédiate
OK     tous ouverts
OK     arrondi
6/6 contrôles réussis
```

### Si un test échoue

Copiez uniquement la ligne d’échec pertinente. Ouvrez à nouveau la session de modification de la page 10, puis donnez le message ci-dessous en remplaçant le texte entre crochets. Relancez ensuite les deux commandes vous-même.

**Demande à Claude Code**

> Voici la sortie observée de verifier.py [coller la ligne ECHEC]. Retrouve dans regles.md la règle concernée. Explique la cause avant de proposer la plus petite correction dans lignes_bilan. Attends mon accord. Ne modifie ni les données ni les tests.

### Si vous voulez annuler

Fermez la session. Extrayez le ZIP d’origine dans un autre dossier vide et ouvrez son `atelier`. L’ancienne copie reste disponible pour comparaison. Pour étudier le corrigé, ouvrez PowerShell dans `corrige` et répétez les mêmes deux commandes.

Le résultat 6/6 porte sur ces six cas. Par exemple, il ne valide pas les durées négatives, les doublons ni un export qui emploie d’autres noms de colonnes.

<a id="p13"></a>

## 13 · Passer de l’exercice à une nouvelle demande

Le responsable du service souhaite comparer le délai des demandes reçues par mail à celui des demandes reçues par le Web. Depuis le dossier `atelier`, relancez la session de lecture de la page 5.

### Commencer par le résultat attendu

**Demande à Claude Code**

> Lis tickets.csv. Pour chaque canal, indique les tickets clos, le total des minutes et leur moyenne. Donne aussi le nombre de tickets encore ouverts. N’écris aucun fichier.

| Canal | Tickets clos | Ouverts | Somme | Moyenne |
| --- | --- | --- | --- | --- |
| mail | 101 et 103 | 1 | 15 min | 7,5 min |
| web | 104 et 106 | 1 | 105 min | 52,5 min |

Chaque canal n’a que deux dossiers clos. Le tableau décrit l’échantillon. Il ne suffit pas à expliquer pourquoi les délais diffèrent. Si un canal reçoit beaucoup plus de tickets, recalculez la moyenne globale avec les durées et les effectifs.

### Un exercice supplémentaire de développement

Fermez Claude avec `/exit`. Dupliquez le dossier `atelier` qui réussit les six tests. Ouvrez PowerShell dans cette copie et relancez la commande de la page 10. Vérifiez le résultat avec le tableau ci-dessus.

**Demande à Claude Code**

> Dans lignes_bilan, conserve les trois premières lignes et ajoute une ligne par canal, en ordre alphabétique. Affiche le nombre de tickets ouverts et la moyenne des clos, ou n.d. si tous sont ouverts. Ne change pas verifier.py. Montre le calcul pour mail et web.

Les six contrôles d’origine peuvent rester verts même si la répartition est fausse. Ils ne regardent que les trois premières lignes. Avant d’utiliser le nouveau rapport, exigez deux contrôles supplémentaires, un par canal.

> **Pour vos propres projets**
>
> Demandez à Claude quel test échouerait si vous inversiez mail et web. S’il ne peut pas en nommer un, la nouvelle fonction reste à vérifier.

<a id="p14"></a>

## 14 · Conserver les règles et reprendre le travail

Après plusieurs jours, trois questions reviennent. Quelles règles faut-il respecter ? Que s’est-il passé pendant la dernière conversation ? Quel est l’état actuel des fichiers ? Chaque question a sa source.

### Les consignes qui durent

Dans l’atelier, `CLAUDE.md` existe déjà. Vous pouvez l’ouvrir dans le Bloc-notes. Pour un autre projet, adaptez ce modèle avec des noms et des commandes qui existent réellement.

**Code à lire**

```markdown
# Travail sur le rapport
- Lire regles.md avant de proposer un calcul.
- Répondre en français et signaler les données manquantes.
- Préserver les données sources et les tests existants.
- Expliquer chaque modification avant de la proposer.
- Vérification manuelle avec python -B verifier.py.
```

Ce fichier fournit du contexte au modèle. Les droits d’accès et les outils disponibles dépendent de la configuration. Dans un projet sans fichier de consignes, `/init` peut aider à préparer un premier texte. Relisez ce qu’il propose. La création de fichiers demande des outils supplémentaires.

### La conversation et l’état réel

**PowerShell**

```powershell
claude --resume --permission-mode default --tools "Read"
```

Dans le dossier du projet, choisissez la conversation souhaitée. Pour reprendre uniquement la plus récente, utilisez `--continue` à la place de `--resume`. Pour étudier une version neuve sans historique de conversation, relancez la commande de la page 5.

**Demande à Claude Code**

> Relis regles.md et bilan.py. Sépare les règles, ce que le code fait actuellement et les contrôles dont tu as vu le résultat. Signale la prochaine vérification. N’annonce aucun test comme réussi sans sa sortie.

Une conversation peut décrire une ancienne version. Pour transmettre le travail à quelqu’un d’autre, conservez dans une note datée la version du fichier, la commande, le résultat observé et la prochaine étape.

Sources · [03 · Référence du terminal](https://code.claude.com/docs/fr/cli-reference) · [07 · Commandes de session](https://code.claude.com/docs/fr/commands) · [09 · Mémoire du projet](https://code.claude.com/docs/fr/memory)

<a id="p15"></a>

## 15 · Choisir ce que Claude peut faire

Quand vous utilisez Claude Code, des contenus nécessaires au traitement de la demande peuvent être transmis au service configuré. Garder ses fichiers sur son disque ne signifie pas que le modèle travaille hors ligne.

### Trois niveaux de travail

| Objectif | Choix dans cet atelier | Vérification humaine |
| --- | --- | --- |
| Comprendre | Read | Nommez les fichiers utiles et contrôlez les citations. |
| Modifier | Read,Edit | Vérifiez le fichier visé et les lignes affectées. |
| Exécuter | Dans PowerShell | Lisez le code et lancez la commande vous-même. |

Dans un projet de confiance, Claude Code peut aussi exécuter des commandes. Le lancement suivant rétablit les outils intégrés disponibles en mode manuel. C’est une option pour la suite, sans nécessité pour terminer le guide.

**PowerShell**

```powershell
claude --permission-mode default
```

**Demande à Claude Code**

> Propose uniquement la commande de test de ce projet, précise dans quel dossier elle s’exécute et si elle modifie des fichiers. Attends mon accord avant de la lancer.

Un test Python exécute du code. Son nom ne garantit pas son innocuité. Vérifiez la commande proposée, le dossier et les scripts appelés. Si un outil demande une autorisation inattendue, refusez-la. Pour interrompre une opération en cours, utilisez `Ctrl + C`. Une interruption ne défait pas les écritures déjà effectuées.

> **Limites des protections**
>
> L’option --tools agit sur les outils intégrés. Des extensions, des outils externes ou des automatisations déjà configurées peuvent avoir leurs propres accès. Un dossier de travail ne constitue pas un environnement isolé. Pour débuter, gardez les exemples fournis et écartez clés, mots de passe et données de clients.

Sources · [03 · Référence du terminal](https://code.claude.com/docs/fr/cli-reference) · [04 · Modes de permission](https://code.claude.com/docs/fr/permission-modes) · [05 · Sécurité](https://code.claude.com/docs/fr/security) · [06 · Utilisation des données](https://code.claude.com/docs/fr/data-usage) · [08 · Mode interactif](https://code.claude.com/docs/fr/interactive-mode)

<a id="p16"></a>

## 16 · Analyser un document ou un projet existant

### Examiner un cahier des charges

Prenez un extrait que vous êtes autorisé à utiliser et enregistrez-le dans un dossier d’essai, sous le nom `besoin.txt`. Retirez les données privées. Vous pouvez commencer avec cette seule phrase.

**Document à analyser**

> Le service répond aux demandes urgentes dans un délai de quatre heures.

Ouvrez PowerShell dans ce dossier puis relancez la session de lecture de la page 5. Donnez le nom exact du document à Claude.

**Demande à Claude Code**

> Lis besoin.txt. Pour chaque exigence, cite la phrase source, indique ce qui est mesurable et pose les questions qui manquent pour écrire un test. Sépare les obligations écrites de tes hypothèses. Ne décide rien à la place du responsable.

Un bon résultat soulève notamment ces questions. Qui classe une demande comme urgente ? Mesure-t-on la première réponse ou la résolution ? Que se passe-t-il la nuit ? Pour un ticket reçu à 17 h, l’échéance dépend de ces réponses.

### Retrouver une règle dans une application

Sur une copie autorisée d’un projet, repérez dans l’Explorateur un fichier d’entrée et un fichier de test. Remplacez les deux noms entre crochets. Si les fichiers ne suffisent pas, demandez à Claude quelle autre pièce lui manque avant d’élargir le périmètre.

**Demande à Claude Code**

> Lis [fichier du programme] et [fichier du test]. Suis une entrée jusqu’au résultat affiché. Pour chaque étape, donne le nom du fichier et de la fonction. Indique où la règle est calculée, quel test la couvre et ce que ces deux fichiers ne permettent pas de conclure. N’écris rien sur le disque.

> **Contrôle à faire**
>
> Rouvrez la fonction citée et le test. La valeur attendue doit être justifiée par une règle indépendante. Un test qui répète exactement le calcul du programme peut reproduire la même erreur.

<a id="p17"></a>

## 17 · Identifier un problème au bon endroit

| Ce qui se passe | Premier contrôle à faire |
| --- | --- |
| Claude ne se lance pas | Rouvrez PowerShell. Tapez claude --version. Si la commande reste inconnue, consultez le dépannage de l’installation avant de réinstaller. |
| Le compte est incorrect | Dans Claude Code, consultez /status. Utilisez /login si une nouvelle authentification est nécessaire. |
| Claude ne voit pas le CSV | Tapez /exit. Dans PowerShell, vérifiez Get-Location et Get-ChildItem -Name. Repérez aussi une éventuelle double extension .csv.txt. |
| Claude ne peut pas éditer | La première session ne propose que Read. Quittez-la et ouvrez celle de la page 10 depuis atelier. |
| Python ouvre le Store | Vérifiez py --version et revenez à la page 8. |
| La moyenne vaut 40 | Vérifiez que le ticket 101, clos en zéro minute, compte dans le diviseur. |
| La moyenne vaut 20 | Vérifiez que les tickets 102 et 105 ne sont pas inclus dans le diviseur. |
| Le test échoue malgré 30 min | Le format demandé est exactement Délai moyen = 30.0 min en troisième ligne. Vérifiez aussi l’accent et les espaces. |

### Commandes à saisir dans Claude Code

| Commande | Utilité |
| --- | --- |
| /help et /doctor | Consulter l’aide ou diagnostiquer la configuration. |
| /permissions | Examiner les permissions déjà accordées. |
| /context et /usage | Distinguer la place prise par la conversation et les informations de consommation du compte. |
| /compact | Résumer la conversation quand elle devient longue. Cela ne recharge pas le quota du compte. |
| /exit | Revenir à PowerShell dans cette session interactive. |

Chaque commande précédée d’une barre oblique s’utilise séparément. Si une commande manque dans votre version, consultez /help.

Sources · [01 · Démarrage rapide](https://code.claude.com/docs/fr/quickstart) · [07 · Commandes de session](https://code.claude.com/docs/fr/commands) · [08 · Mode interactif](https://code.claude.com/docs/fr/interactive-mode)

<a id="p18"></a>

## 18 · Documentation et conditions de l’exercice

Les neuf premiers liens mènent à la documentation d’Anthropic. Les menus, les limites d’utilisation et les options proposées peuvent changer selon la version installée, le compte et les règles de votre organisation.

- [01 · Démarrage rapide](https://code.claude.com/docs/fr/quickstart) — Compte, installation et première connexion
- [02 · Configuration](https://code.claude.com/docs/fr/setup) — Prérequis et mises à jour
- [03 · Référence du terminal](https://code.claude.com/docs/fr/cli-reference) — Options de lancement et sélection des outils
- [04 · Modes de permission](https://code.claude.com/docs/fr/permission-modes) — Mode manuel et planification
- [05 · Sécurité](https://code.claude.com/docs/fr/security) — Confiance accordée au dossier et limites
- [06 · Utilisation des données](https://code.claude.com/docs/fr/data-usage) — Données envoyées et cadre du compte
- [07 · Commandes de session](https://code.claude.com/docs/fr/commands) — Aide, diagnostic, reprise et utilisation
- [08 · Mode interactif](https://code.claude.com/docs/fr/interactive-mode) — Clavier, interruption et choix du mode
- [09 · Mémoire du projet](https://code.claude.com/docs/fr/memory) — Instructions de CLAUDE.md et mémoire automatique
- [10 · Microsoft · WinGet](https://learn.microsoft.com/fr-fr/windows/package-manager/winget/install) — Installer une application par son identifiant
- [11 · Python sous Windows](https://docs.python.org/fr/3/using/windows.html) — Gestionnaire Python et commandes
- [12 · Téléchargements Python](https://www.python.org/downloads/windows/) — Source de l’installateur pour Windows

### Ce qui a été vérifié

Les scripts de départ et de correction ont été exécutés localement sous Windows avec Python 3.12.14. Le résultat passe de 2/6 à 6/6. Les six lignes du CSV ont été construites pour cette leçon. Elles ne proviennent pas d’un service d’assistance réel.

Les consignes à adresser à Claude sont des exemples à essayer. L’installation, la connexion au compte et le parcours interactif avec Claude Code n’ont pas été exécutés pour ce guide. Les résultats attendus sont ceux de la solution de référence.

> **Pour réutiliser cette méthode**
>
> Commencez par un petit fichier que vous pouvez vérifier vous-même. Décrivez le résultat attendu. Décidez ce qui peut changer. Conservez un cas normal, un cas limite et un cas sans données.
