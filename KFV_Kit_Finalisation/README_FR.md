# KFV — Kit de démarrage technique (prototype)

## Contenu
- `frontend/` : interface web citoyenne, création et suivi privé d'un signalement.
- `backend/` : API FastAPI + base SQLite, gestion des signalements, statut admin, planification simple des équipes, évaluations et signalements d'abus.
- `docs/ETAPES_FINALISATION.md` : feuille de route de réalisation.

## Prérequis
- Ordinateur Windows, macOS ou Linux.
- Python 3.10+ installé.
- Visual Studio Code.
- Extension VS Code « Python » recommandée.

## Lancer le prototype en local
1. Décompresser le ZIP dans un dossier, par exemple `Documents/KFV`.
2. Ouvrir VS Code → File/Fichier → Open Folder/Ouvrir un dossier → choisir le dossier `KFV_Kit_Finalisation`.
3. Ouvrir un terminal dans VS Code : Terminal → New Terminal.
4. Entrer dans le backend : `cd backend`
5. Créer un environnement : `python -m venv .venv`
6. Windows PowerShell : `.venv\\Scripts\\Activate.ps1` ; macOS/Linux : `source .venv/bin/activate`
7. Installer les dépendances : `pip install -r requirements.txt`
8. Définir une vraie clé admin avant le lancement. Exemple PowerShell : `$env:KFV_ADMIN_KEY="une-cle-longue-et-aleatoire"` ; macOS/Linux : `export KFV_ADMIN_KEY="une-cle-longue-et-aleatoire"`.
9. Lancer : `uvicorn main:app --reload`
10. Vérifier `http://127.0.0.1:8000/health`. Documentation API : `http://127.0.0.1:8000/docs`.
11. Ouvrir `frontend/index.html` dans un navigateur (ou utiliser Live Server de VS Code sur le port 5500).

## Limites importantes
Ceci est un prototype pédagogique local, pas un service public prêt à être lancé. Il n'a pas encore de comptes citoyens/agents, de pièces jointes, de géolocalisation, de notifications, de modération complète, de chiffrement des données au repos, de sauvegardes automatisées, ni de journal d'audit complet. Le tableau admin API est protégé par une clé de démonstration ; il faut remplacer cela par une authentification robuste et des rôles avant tout pilote réel. Ne pas y saisir de vraies plaintes sensibles.
