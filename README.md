# MedCare Clinic

**Prise de rendez-vous et gestion d’une clinique**

Un visiteur recherche un médecin par spécialité, consulte sa fiche et réserve un créneau. L’équipe de la clinique retrouve la demande dans un tableau de bord et suit son traitement jusqu’à la fin de la consultation.

> [!NOTE]
> Cette démonstration utilise des données fictives. N’y saisissez aucune information médicale ou personnelle réelle.

## Deux espaces

| Espace public | Espace du personnel |
| --- | --- |
| Explorer les spécialités et rechercher un médecin | Mettre à jour les fiches des médecins et les spécialités |
| Choisir une date et une heure de consultation | Filtrer les rendez-vous et modifier leur statut |
| Envoyer un message à la clinique | Consulter les messages et les statistiques d’activité |

Le formulaire refuse les dates passées, les dimanches et les créneaux déjà réservés pour le même médecin. Les demandes commencent au statut **En attente**. Le personnel peut ensuite les marquer comme confirmées, terminées ou annulées.

## Installation locale

Avec Git et Python 3.12, exécutez ces commandes dans PowerShell sur une base vierge.

```powershell
git clone https://github.com/jarouismain-crypto/MedCare-Clinic.git
cd MedCare-Clinic
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver
```

Ouvrez [localhost:8000](http://127.0.0.1:8000/). Pour relancer le serveur, seule la dernière commande est nécessaire.

**Alternative sous Windows** — Après le clonage, lancez une fois `INSTALLER_WINDOWS.bat`, puis `LANCER_MEDCARE.bat`. Ces scripts utilisent leur propre environnement `venv`.

### Accès de démonstration

| Espace | Identifiant | Mot de passe |
| --- | --- | --- |
| [Tableau de bord](http://127.0.0.1:8000/dashboard/) | `admin` | `admin123` |

> [!WARNING]
> Réservez `seed_demo` à une base de test. Chaque exécution réinitialise les mots de passe des comptes de démonstration. Les réglages du dépôt sont prévus pour le développement local.

## Tester une réservation

1. Ouvrez [l’annuaire](http://127.0.0.1:8000/medecins/) et choisissez un médecin.
2. Dans [Rendez-vous](http://127.0.0.1:8000/rendez-vous/), sélectionnez une date à venir hors dimanche et un créneau libre. Complétez le formulaire avec des données fictives.
3. Essayez une deuxième réservation pour le même médecin, à la même date et à la même heure. Le formulaire doit signaler le conflit.
4. Connectez-vous au [planning du personnel](http://127.0.0.1:8000/dashboard/rendez-vous/) et confirmez la première demande.

## Architecture

- [Modèles Django](core/models.py) — spécialités, médecins, rendez-vous et messages, stockés dans SQLite.
- [Formulaires](core/forms.py) — validation des dates et détection des conflits de réservation.
- [Vues](core/views.py) — parcours public, accès du personnel et calcul des indicateurs.
- [Interface](templates/) — gabarits Django, Bootstrap 5 et graphiques Chart.js.
- [Données de démonstration](core/management/commands/seed_demo.py) — initialisation de la clinique de test.
