# Système d'Indexation et de Recherche de Documents

Un mini moteur de recherche en Python pour indexer et rechercher dans des documents texte.

## 📋 Description

Ce projet implémente un système simple d'indexation et de recherche de documents utilisant un **index inversé**. Il permet de rechercher rapidement dans quels documents un mot apparaît.

### Fonctionnalités

- ✅ Lecture automatique de tous les fichiers `.txt` dans le dossier `corpus/`
- ✅ Nettoyage des textes (minuscules, suppression de la ponctuation)
- ✅ Suppression des stopwords (mots vides en français)
- ✅ Construction d'un index inversé (mot → liste de documents)
- ✅ Recherche rapide par mot-clé
- ✅ Interface en ligne de commande simple

## 🚀 Installation

### Prérequis

- Python 3.7 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. Installer NLTK :
```bash
pip install nltk
```

2. Télécharger les stopwords français :
```bash
python -c "import nltk; nltk.download('stopwords')"
```

## 📁 Structure du Projet

```
.
├── preprocess.py          # Nettoyage et prétraitement des textes
├── inverted_index.py      # Gestion de l'index inversé
├── search.py              # Indexation des fichiers du corpus
├── cli.py                 # Interface en ligne de commande
├── corpus/                # Dossier contenant les documents à indexer
│   ├── doc1.txt
│   ├── doc2.txt
│   ├── doc3.txt
│   └── black.txt
└── README.md
```

## 💻 Utilisation

### Lancer le programme

```bash
python cli.py
```

### Fonctionnement

1. Le programme indexe automatiquement tous les fichiers `.txt` du dossier `corpus/`
2. Il affiche les statistiques (nombre de mots indexés, nombre de documents)
3. Vous pouvez ensuite taper un mot pour voir dans quels documents il apparaît
4. Tapez `quit` pour quitter le programme

### Exemple d'utilisation

```
==================================================
  SYSTÈME DE RECHERCHE DE DOCUMENTS
==================================================

Indexation de 4 fichier(s)...
  ✓ doc1.txt indexé (25 mots)
  ✓ doc2.txt indexé (22 mots)
  ✓ doc3.txt indexé (20 mots)
  ✓ black.txt indexé (450 mots)

Nombre de mots indexés : 320
Nombre total de documents : 4

--------------------------------------------------

Tape un mot (ou 'quit' pour quitter) : python
✓ Le mot 'python' a été trouvé dans 1 document(s) :
  - doc1.txt

Tape un mot (ou 'quit' pour quitter) : intelligence
✓ Le mot 'intelligence' a été trouvé dans 2 document(s) :
  - doc1.txt
  - doc2.txt

Tape un mot (ou 'quit' pour quitter) : quit
Au revoir !
```

## 🔧 Comment ça marche ?

### 1. Prétraitement (`preprocess.py`)

Le module nettoie les textes en :
- Convertissant tout en minuscules
- Supprimant la ponctuation
- Découpant en mots
- Éliminant les stopwords (le, la, de, un, etc.)

### 2. Index inversé (`inverted_index.py`)

L'index inversé est une structure de données qui associe chaque mot à la liste des documents où il apparaît :

```
{
  "python": ["doc1.txt"],
  "intelligence": ["doc1.txt", "doc2.txt"],
  "développement": ["doc1.txt", "doc3.txt"]
}
```

### 3. Indexation (`search.py`)

Ce module lit tous les fichiers du corpus, les nettoie et construit l'index inversé.

### 4. Interface CLI (`cli.py`)

Interface simple en ligne de commande pour interagir avec le système.

## 📝 Ajouter vos propres documents

Pour ajouter vos propres documents à indexer :

1. Créez un fichier `.txt` dans le dossier `corpus/`
2. Ajoutez votre contenu en français
3. Relancez le programme avec `python cli.py`

Le nouveau document sera automatiquement indexé !

## 🎓 Concepts utilisés

- **Index inversé** : Structure de données pour la recherche rapide
- **Stopwords** : Mots courants sans valeur sémantique
- **Tokenisation** : Découpage du texte en mots
- **Prétraitement de texte** : Nettoyage et normalisation

## 📚 Bibliothèques utilisées

- **NLTK** (Natural Language Toolkit) : Pour les stopwords français
- **collections.defaultdict** : Pour gérer l'index inversé
- **string** : Pour la manipulation de chaînes de caractères

## 🐛 Dépannage

### Erreur d'import NLTK

Si vous obtenez une erreur lors de l'import, téléchargez les stopwords :
```bash
python -c "import nltk; nltk.download('stopwords')"
```

### Aucun fichier trouvé

Vérifiez que le dossier `corpus/` existe et contient des fichiers `.txt`

## 📄 Licence

Projet éducatif - Libre d'utilisation
