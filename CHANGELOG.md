# Journal des changements

Toutes les évolutions notables du projet sont notées ici. Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versions numérotées selon [SemVer](https://semver.org/lang/fr/).

## [Non publié]

### Ajouté

- Fondations du dépôt : présentation (README), document d'architecture, règles de travail (CLAUDE.md), glossaire métier français ↔ anglais, `.gitignore` et `.editorconfig`.
- Règles d'interface validées sur maquette (`docs/INTERFACE.md`).
- Squelette de l'appli : serveur Django, base PostgreSQL + PostGIS, page « Bonjour » installable et utilisable sans réseau, connexion avec un compte personnel.
- Installation avec Docker Compose (`deploy/README.md`) et tests automatiques à chaque Pull Request.

### Modifié

- Architecture en version 0.4 : rôle et fin de vie des maquettes visuelles, choix d'une bibliothèque de composants ajouté aux questions ouvertes.
