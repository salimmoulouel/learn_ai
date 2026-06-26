# Premier Agent - Apprentissage Python & LLM

Ce projet est un bac à sable (sandbox) pour apprendre à interagir avec des modèles de langage (LLMs) en Python, en utilisant la librairie `litellm`. Il illustre plusieurs concepts clés de l'ingénierie de prompt et de la gestion de projet Python moderne.

## 🚀 Fonctionnalités

Le projet contient actuellement deux scripts illustrant des concepts différents :

1. **`hello.py`** : Les bases de l'interaction avec un LLM.
   - Utilisation du rôle `system` pour définir le comportement de l'IA (Expert Software Engineer).
   - Envoi de prompts via le rôle `user`.
2. **`base64Responder.py`** : Ingénierie de prompt avancée (Formatage strict).
   - Utilisation d'un prompt système dictatorial (Temperature à 0.0).
   - Démonstration du **Few-Shot Prompting** (apprentissage par l'exemple) en injectant de fausses réponses via le rôle `assistant` pour forcer l'IA à répondre exclusivement en Base64.

## 🛠️ Stack Technique

- **Python** : >= 3.11
- **Gestionnaire de paquets / Environnement** : [uv](https://github.com/astral-sh/uv) (rapide et moderne)
- **Librairies principales** :
  - `litellm` : Pour unifier les appels vers n'importe quelle API LLM (OpenAI, Gemini, Anthropic...).
  - `python-dotenv` : Pour sécuriser et charger les clés d'API depuis l'environnement local.

## ⚙️ Installation & Configuration

### 1. Prérequis
Assurez-vous d'avoir Python installé. Ce projet utilise `uv` pour gérer les dépendances de manière performante.

### 2. Clés d'API
Ne commitez **JAMAIS** vos clés d'API. 
Créez un fichier nommé `.env` à la racine du projet (ce fichier est ignoré par Git) et ajoutez votre clé :

```env
OPENAI_API_KEY=sk-votre_vraie_cle_ici
```

*(Note : Même si le modèle par défaut dans le code est gpt-4o, litellm permet de changer facilement de fournisseur en adaptant la clé et le nom du modèle).*

### 3. Lancer un script

L'avantage d'utiliser `uv` est que vous n'avez pas besoin d'activer manuellement l'environnement virtuel. Lancez simplement :

```bash
# Pour lancer le script de base
uv run hello.py

# Pour lancer l'exercice Base64
uv run base64Responder.py
```

`uv run` se chargera de lire le `pyproject.toml`, de créer le `.venv` s'il n'existe pas, d'installer les dépendances manquantes, et d'exécuter le script dans l'environnement isolé.
