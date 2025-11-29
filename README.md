# xquerypy

Un outil simple en ligne de commande pour exécuter des requêtes XQuery (XPath) sur un fichier XML.

## Installation

### Prérequis : Python

xsltpy nécessite Python 3.8 ou supérieur.

#### Sous Windows
1. Téléchargez Python depuis le site officiel : [python.org](https://www.python.org/downloads/).
2. Lors de l'installation, cochez l'option "Add Python to PATH" pour rendre Python accessible depuis la ligne de commande.
3. Ouvrez une invite de commande (cmd) ou PowerShell et vérifiez l'installation :
   ```cmd
   python --version
   ```

#### Sous macOS/Linux
Python est généralement préinstallé. Si nécessaire, installez-le via votre gestionnaire de paquets (par exemple, `brew install python` sur macOS ou `apt install python3` sur Ubuntu).

### Installation d'uv

uv est un gestionnaire de paquets Python rapide.

#### Sous Windows
Ouvrez PowerShell en tant qu'administrateur et exécutez :
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
Ajoutez `uv` à votre PATH si nécessaire (il devrait l'être automatiquement).

#### Sous macOS/Linux
Exécutez dans un terminal :
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Vérifiez l'installation :
```bash
uv --version
```

Clonez ou [téléchargez ce dépôt](https://github.com/lemire/xquerypy/archive/refs/heads/main.zip), puis naviguez vers le répertoire du projet.

## Usage

Pour exécuter une requête XQuery sur un fichier XML, utilisez la commande suivante :

```bash
uv run --with=saxonche xquerypy.py <fichier_xml> [-q <requete_xquery> | -f <fichier_requete>] [-o <fichier_sortie>]
```

- `<fichier_xml>` : Chemin vers le fichier XML d'entrée.
- `-q <requete_xquery>` : Requête XQuery en tant que chaîne (ex. `for $item in //item return $item/name`).
- `-f <fichier_requete>` : Chemin vers un fichier .xquery contenant la requête.
- `-o <fichier_sortie>` : (Optionnel) Chemin vers le fichier de sortie. Si omis, la sortie est affichée sur la console.

## Exemples

### Exemple 1 : Extraire tous les noms d'éléments (XPath simple)

```bash
uv run --with=saxonche xquerypy.py exemple.xml -q "//item/name"
```

### Exemple 2 : Sauvegarde dans un fichier

```bash
uv run --with=saxonche xquerypy.py exemple.xml -q "//item/name" -o resultat.txt
```

### Exemple 3 : Compter les éléments

```bash
uv run --with=saxonche xquerypy.py exemple.xml -q "count(//item)"
```

### Exemple 4 : Requête FLWOR

```bash
uv run --with=saxonche xquerypy.py exemple.xml -q "for \$item in //item where \$item/price > 10 order by \$item/name return \$item/name"
```

### Exemple 5 : Utiliser un fichier de requête

```bash
uv run --with=saxonche xquerypy.py exemple.xml -f query.xquery -o resultat.xml
```

Où `query.xquery` contient la requête XQuery.
