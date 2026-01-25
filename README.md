# 📺 YouTube-to-Blog AI Crew
---

## 📄 Technical Report

A detailed technical report describing the architecture, concepts, and implementations used in this project is available below:

➡️ **[Download Technical Report (PDF)](./Technical_report.pdf)**

---

Ce projet utilise une équipe d'agents IA autonomes pour transformer des vidéos YouTube complexes en articles de blog structurés, éducatifs et engageants. Il cible spécifiquement la chaîne **@TechWithTim** pour extraire des connaissances techniques de pointe.

## 📋 Architecture du Système

Le workflow repose sur une collaboration séquentielle entre deux agents experts :

1. **Senior Blog Researcher** : Localise les vidéos pertinentes sur la chaîne cible et extrait les points clés, les concepts techniques et les démonstrations.
2. **Senior Blog Writer** : Synthétise les recherches pour rédiger un article narratif, clair et optimisé pour la lecture web.

## 🛠️ Stack Technique

* **Orchestration** : [CrewAI](https://crewai.com) (Gestion des processus séquentiels).
* **Intelligence Artificielle** : Google Gemini 2.0 Flash (Haute vitesse d'inférence).
* **Outils de Recherche** : `YoutubeChannelSearchTool` (Recherche sémantique intra-chaîne).
* **Langage** : Python 3.10+.

## 🚀 Installation

### 1. Cloner le repository

```bash
git clone https://github.com/votre-username/AI-Agent-for-Blog-writer.git
cd AI-Agent-for-Blog-writer

```

### 2. Configurer les API

Créez un fichier `.env` à la racine :

```env
GOOGLE_API_KEY=votre_cle_gemini

```

### 3. Installer les dépendances

```bash
pip install crewai langchain-google-genai crewai-tools python-dotenv

```

## 📂 Structure du Projet

* `tools.py` : Configuration de l'outil `YoutubeChannelSearchTool` ciblant @TechWithTim.
* `agents.py` : Définition des agents (Rôles : Chercheur et Rédacteur).
* `tasks.py` : Définition des objectifs de recherche et des critères de rédaction.
* `crew.py` : Assemblage de la "Crew" et exécution du processus.

## ⚙️ Détail des Agents

| Agent | Rôle | Tool Principal |
| --- | --- | --- |
| **Researcher** | Analyseur de contenu vidéo | `YoutubeChannelSearchTool` |
| **Writer** | Narrateur technologique | Raisonnement LLM (Gemini) |

## 📝 Utilisation

Par défaut, le système recherche des informations sur **"Python Programming"**. Vous pouvez modifier le sujet dans `crew.py`.

```python
# Lancement de la génération
result = crew.kickoff(inputs={'topic': 'Advanced Python Decorators'})

```

L'article final sera automatiquement généré et sauvegardé dans le fichier `new_blog_post.md`.

## 🛡️ Licence

Ce projet est distribué sous la licence MIT.

---
