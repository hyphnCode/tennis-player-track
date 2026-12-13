# 🎾 Tennis Player Track

Application Streamlit permettant de suivre l'actualité de joueurs de tennis.

## Fonctionnalités

- Sélection d'un joueur ATP
- Lancement d'un workflow n8n
- Collecte d'articles RSS
- Analyse des actualités avec l'IA
- Catégorisation automatique
- Synthèse des informations importantes

## Prérequis
 - Compte n8n avec les authentifications suivantes:
    - OpenAI (model gpt-40-mini)
    - Supabase
    - Brevo 
 - Accès à https://rapidapi.com/hub et abonnement à "Tennis API - ATP WTA ITF"

 
## Installation

### Cloner le projet

```bash
git clone https://github.com/hyphnCode/tennis-player-track.git
```

### Installer les dépendances

```bash
pip install -r requirements.txt
```

### Charger le projet dans n8n
 - Charger le fichier workflows/DemoDayProject.json dans n8n
 - Publier le workflow

## Configuration

### Variables d'environnement
Créer un fichier `.env` contenant :

```text
RAPID_API_KEY=
N8N_PROD_URL=
```
La clé API "RAPID_API_KEY" s'obtient en s'inscirivant sur https://rapidapi.com/hub
Puis s'abonner à "Tennis API - ATP WTA ITF" (Consulter la doc pour plus d'informations)

"N8N_PROD_URL" correspond au lien http PROD du trigger (NewsRequest) après chargement du DemoDayProject.json dans n8n

### Table supabase
Créer une table dans supabase
```sql
CREATE TABLE TennisNews (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    requester TEXT,
    player TEXT,	
    category TEXT,
    importance INTEGER,
    importance_label TEXT,
    title TEXT,
    summary TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

### Lancer l'application

```bash
python -m streamlit run main.py
```

## Technologies utilisées
- Python
- Streamlit
- n8n
- OpenAI
- Supabase
- RSS Feeds

## Auteurs
Florian JOURDAN | Thomas METIER | Adlane HASSEN KHODJA
