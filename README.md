# MedCare Clinic

Application web Django complète pour une clinique privée.

## Fonctionnalités

### Site public
- Accueil moderne et responsive
- Présentation des spécialités
- Liste et recherche des médecins
- Profil détaillé de chaque médecin
- Prise de rendez-vous avec validation
- Blocage des créneaux déjà réservés
- Page de confirmation avec référence
- Formulaire de contact
- Mode clair / sombre

### Administration personnalisée
- Tableau de bord avec statistiques et graphique
- Gestion des rendez-vous et de leur statut
- CRUD des médecins
- CRUD des spécialités
- Consultation et suppression des messages
- Admin Django natif disponible

## Installation rapide sur Windows

1. Décompressez le dossier.
2. Double-cliquez sur `INSTALLER_WINDOWS.bat` une seule fois.
3. Double-cliquez ensuite sur `LANCER_MEDCARE.bat`.
4. Ouvrez `http://127.0.0.1:8000/`.

Le navigateur peut s'ouvrir automatiquement.

## Installation manuelle

```powershell
cd MedCare_Clinic
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

## Comptes de démonstration

- Tableau de bord personnalisé : `http://127.0.0.1:8000/dashboard/`
- Admin Django : `http://127.0.0.1:8000/admin-django/`
- Utilisateur : `admin`
- Mot de passe : `admin123`

Changez le mot de passe avant une vraie mise en production.

## Structure

```text
MedCare_Clinic/
├── core/                  # Modèles, vues, formulaires et logique métier
├── medcare/               # Configuration Django
├── static/                # CSS et JavaScript
├── templates/             # Pages publiques et dashboard
├── manage.py
├── requirements.txt
├── INSTALLER_WINDOWS.bat
└── LANCER_MEDCARE.bat
```

## Technologies

- Django
- SQLite
- Bootstrap 5
- Bootstrap Icons
- Chart.js
- HTML, CSS et JavaScript personnalisés

## Mise en production

Pour une vraie mise en ligne :
- définir `DEBUG = False` ;
- utiliser une clé secrète stockée dans une variable d'environnement ;
- configurer `ALLOWED_HOSTS` ;
- utiliser PostgreSQL ;
- ajouter un service d'e-mail ;
- servir les fichiers statiques avec WhiteNoise ou un serveur web.
