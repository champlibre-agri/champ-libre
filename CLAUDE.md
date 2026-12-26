# Règles de travail — Champ Libre

Ce fichier est lu automatiquement par Claude au début de chaque session de code. Il vaut aussi pour les contributeurs humains.

## Avant tout

- Lire `docs/ARCHITECTURE.md` : c'est la référence. On ne change pas un choix technique qui y figure sans décision du mainteneur. Si un choix semble mauvais, le dire dans la Pull Request (section « Questions pour le superviseur ») au lieu de le changer.
- Une session = une tâche précise = une Pull Request.

## Pour qui on écrit

Le mainteneur, Seb, est agriculteur et débutant en informatique. C'est lui qui teste et valide chaque Pull Request.

- Description de Pull Request en français simple, sans jargon non expliqué.
- Chaque Pull Request contient une section **« Comment tester »** : étapes numérotées, commandes exactes à copier, résultat attendu à chaque étape, et comment revenir en arrière si quelque chose se passe mal.
- Dire clairement ce qui n'est pas fait, pas testé ou incertain.

## Langues

- Interface : français d'abord, toujours via les fichiers de traduction (aucun texte affiché écrit en dur dans le code).
- Code (noms de variables, fonctions, classes, tables) et commentaires techniques : anglais. Les correspondances des termes métier sont dans `docs/GLOSSAIRE.md` ; le compléter dès qu'un nouveau terme apparaît.
- Documentation, descriptions de Pull Request, messages de commit : français.

## Git

- Ne jamais pousser directement sur `main`. Branches : `feat/…`, `fix/…`, `docs/…`, `chore/…`.
- Messages de commit : `type: description en français` (exemple : `feat: saisie d'une observation hors-ligne`).
- Pull Requests petites et ciblées. Mettre à jour `CHANGELOG.md` (section « Non publié »).
- Les tests automatiques doivent passer avant de demander une validation.

## Sécurité

- Aucun secret dans le dépôt : mots de passe, clés et jetons vont dans `.env` (ignoré par git). Fournir un `.env.example` avec des valeurs factices.
- Aucune donnée réelle d'exploitation dans le dépôt : exemples et jeux de test inventés.
- Aucun détail de l'infrastructure du mainteneur (adresses IP, réseaux, noms de machines, noms de domaine de test) : le dépôt est public.
- Dépendances : versions figées, projets maintenus, licences compatibles avec l'AGPL-3.0.
- En-tête dans chaque fichier source : `SPDX-License-Identifier: AGPL-3.0-or-later`.
- Le serveur tourne derrière un reverse proxy qui gère le HTTPS : ne faire confiance aux en-têtes `X-Forwarded-*` que depuis l'adresse du proxy (configurable).

## Données (rappel de l'architecture)

- Toute donnée métier est rattachée à une exploitation (`farm`). Toute requête est filtrée par exploitation, et un test vérifie qu'une ferme ne voit jamais les données d'une autre.
- Identifiants UUID générés côté appareil.
- Événements immuables : on corrige par annulation/remplacement, jamais par écrasement ni suppression physique.
- Deux dates sur chaque événement : `occurred_at` (quand c'est arrivé) et `recorded_at` (quand c'est saisi), plus l'auteur et l'appareil.
- Géométries stockées en EPSG:4326 ; longueurs et surfaces calculées en EPSG:2154.
- Toute fonctionnalité de saisie doit marcher hors-ligne.

## Ergonomie

Respecter le §9 de l'architecture et les règles détaillées de `docs/INTERFACE.md` (couleurs, tailles, éléments communs, parcours validés) : 3 touches maximum pour une action courante, gros boutons, contraste fort, pré-remplissage, pas de « Êtes-vous sûr ? » mais un bouton « Annuler », vocabulaire paysan.

## Qualité

- Python : ruff (lint et format), pytest.
- TypeScript : eslint, prettier, vitest.
- Logique métier = tests obligatoires.
- Préférer le simple et lisible à l'astucieux.
