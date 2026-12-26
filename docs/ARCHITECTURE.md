# Champ Libre — Document d'architecture

**Version 0.4 — 13 décembre 2026 — Statut : validé dans les grandes lignes, détails à affiner au fil des phases**

Ce document est la référence technique du projet. Toute personne (ou conversation Claude) qui travaille sur le code le lit avant d'agir. Les détails propres à l'infrastructure du mainteneur (réseau, adresses, machines) ne sont volontairement **pas** publiés ici.

---

## 1. Vision

Champ Libre est un outil de gestion d'exploitation agricole **libre, gratuit et simple**, utilisable au champ sur smartphone, même sans réseau, et au bureau sur ordinateur. Il va du quotidien (observations, troupeaux, clôtures, pâturage, stocks) jusqu'à la gestion (coûts, trésorerie), avec un historique complet.

Hébergement visé : une **plateforme centrale**, gérée par le mainteneur (Seb), qui accueille plusieurs exploitations, chacune ne voyant que ses données. Le logiciel étant libre, chacun peut aussi l'installer chez soi.

## 2. Ferme pilote

Le développement part d'une exploitation réelle :

- polyculture-élevage : brebis viande et chèvres laitières (environ 200 animaux), transformation fromagère de tout le lait, vente directe à la ferme et sur les marchés ;
- environ 220 ha et 40 parcelles, plus de 20 km de clôtures électriques et de nombreux km de grillage ursus ;
- smartphones Android ; boucles électroniques lues au bâton RFID ;
- outils déjà utilisés : papier, tableur, logiciel de troupeau en ligne, logiciel de parcelles, logiciel de comptabilité agricole.

Conséquences : volume de données modeste, clôtures et cartographie au cœur du besoin, traçabilité fromage → vente importante, cohabitation avec les outils existants (§13).

## 3. Principes non négociables

1. **Simple pour tous** — conçu pour des personnes peu à l'aise avec l'informatique (voir §9).
2. **Hors-ligne d'abord** — toute saisie fonctionne sans réseau ; la synchronisation se fait seule au retour du réseau. Prévu dès le premier jour.
3. **Tout est historisé** — on n'efface jamais, on corrige par un nouvel enregistrement. On sait toujours qui a fait quoi, quand, et depuis quel appareil.
4. **Ajout à la volée** — on peut créer un élément manquant (médicament, aliment, pièce…) au moment de la saisie ; il est marqué « à compléter » et apparaît dans une liste à finir au bureau.
5. **Une donnée se saisit une seule fois, à un seul endroit** — puis elle est réutilisée partout (stock, coûts, compta, traçabilité).
6. **Les données appartiennent à l'agriculteur** — export complet possible à tout moment (CSV, GeoJSON), formats ouverts.
7. **Modulaire** — un module = un domaine. Chaque module livré est utilisable seul.
8. **Libre** — licence **AGPL-3.0-or-later**.

## 4. Vue d'ensemble

```
   Smartphone        Tablette          Ordinateur
       └──────────────┬──────────────────┘
          UNE SEULE APPLI (web installable / PWA)
          - base de données locale dans l'appareil
          - fonctionne sans réseau
          - file d'attente des saisies à envoyer
                      │  synchronisation (HTTPS)
                      ▼
       Reverse proxy de l'hébergeur (HTTPS, certificats)
                      │  HTTP, réseau interne isolé
                      ▼
 ┌──────────── VM Debian 13 (réseau dédié) ─────────────┐
 │  Caddy interne : aiguillage                           │
 │    ├── fichiers de l'appli (PWA)                      │
 │    └── API Django (Python) : règles, droits, synchro  │
 │           ├── PostgreSQL + PostGIS (données, carto)   │
 │           └── stockage des photos / fichiers          │
 │  Sauvegardes : dump quotidien + sauvegarde de la VM   │
 └───────────────────────────────────────────────────────┘
          Chaque morceau tourne dans un conteneur Docker
```

Installation autonome (sans reverse proxy, par exemple chez un particulier) : Caddy gère lui-même le HTTPS et les certificats. C'est un seul réglage à changer.

## 5. Choix techniques

| Couche | Choix | Pourquoi | Écarté |
|---|---|---|---|
| Appli (téléphone, tablette, PC) | **PWA** : Vue 3 + TypeScript + Vite + vite-plugin-pwa | Une seule appli pour tous les écrans, installable depuis le navigateur, fonctionne hors-ligne ; très bien supportée sur Android | App Android séparée dès le départ |
| Lecture des boucles (bâton RFID Bluetooth) | **Web Serial** dans Chrome sur Android (piste principale, à confirmer par test) | Le bâton parle en Bluetooth série ; Chrome sur Android sait s'y connecter directement, sans appli native | — |
| Appli Android « magasin » (plus tard) | **Capacitor** (emballe la même appli) | Seulement si besoin : GPS en arrière-plan, diffusion F-Droid / Play Store, ou si Web Serial ne convient pas pour le bâton (Web Serial n'existe pas dans Capacitor : il faudrait alors un plugin Bluetooth natif) | Réécriture native |
| Base locale sur l'appareil | IndexedDB via **Dexie.js** | Stockage robuste dans le navigateur | localStorage (trop limité) |
| Cartes | **MapLibre GL JS** | Libre, fluide sur mobile, cache hors-ligne possible | Google Maps (propriétaire) |
| Fonds de carte | **IGN Géoplateforme** (photos aériennes, plan IGN, cadastre) + OpenStreetMap | Données publiques ouvertes, précises en France | — |
| API / serveur | **Django** (Python, version LTS) + **Django Ninja** + GeoDjango | Très mature ; comptes, droits, traductions, migrations inclus ; géographie native ; interface d'administration offerte | Microservices (trop complexe) |
| Base de données | **PostgreSQL + PostGIS** | Référence pour la carto : longueurs de clôtures, surfaces, « quel lot est dans ce paddock ? » | MariaDB (cartographie limitée) |
| Historique | Événements immuables + **django-pghistory** | Trace complète de toute modification | — |
| Déploiement | **Docker Compose** + **Caddy** (aiguillage interne ; HTTPS automatique seulement en installation autonome) | Installation identique partout | Installation « à la main » |
| Code | **GitHub** (organisation `champlibre-agri`, dépôt public) + GitHub Actions | Historique, relecture, tests automatiques | — |

Architecture serveur : **monolithe modulaire** — un seul programme serveur, découpé en modules bien séparés.

## 6. Principes de données

- **L'exploitation partout** : chaque donnée métier appartient à une exploitation (`farm` dans le code), avec isolation stricte entre fermes. Un utilisateur peut appartenir à plusieurs exploitations avec un rôle différent (associé, salarié, stagiaire, vétérinaire, comptable en lecture seule…).
- **Identifiants UUID créés sur l'appareil** : création hors-ligne sans risque de doublon.
- **Deux grandes familles** (modèle inspiré de farmOS) :
  - **Fiches** (les « choses ») : animal, lot, parcelle, paddock, tronçon de clôture, électrificateur, point d'eau, bâtiment, matériel, article de stock, recette…
  - **Événements** (ce qui se passe) : observation, tâche, soin, pesée, lutte, mise bas, mouvement d'animaux, mesure de tension, entrée/sortie de stock, fabrication, vente, intervention culturale, entretien, achat…
  - L'état actuel (stock restant, lot présent dans tel paddock, animal en délai d'attente) est **calculé à partir des événements**.
- **On ne supprime pas, on corrige** : annulation/remplacement, comme en comptabilité. Supprimer = masquer.
- **Deux dates** : quand c'est arrivé (`occurred_at`) et quand c'est saisi (`recorded_at`).
- **Traçabilité** sur chaque enregistrement : qui, quand, quel appareil.
- **Géographie** : points (observations), lignes (clôtures), polygones (parcelles, paddocks). Stockés en WGS84 (EPSG:4326) ; longueurs et surfaces calculées en Lambert-93 (EPSG:2154).
- **Espèces, races, catégories, types de clôture = des données, pas du code**.
- **Unités** : chaque article a son unité (kg, L, botte, balle ronde, piquet, rouleau…) avec conversions.

## 7. Modules

| Module | Contenu principal |
|---|---|
| Socle | exploitations, utilisateurs, rôles, journal d'audit, photos/fichiers, paramètres, synchro |
| Carte & terrain | parcelles (import Telepac), îlots, paddocks, points d'eau, bâtiments, fonds de carte hors-ligne |
| Clôtures | tronçons tracés sur photo aérienne ou en marchant ; type (électrique : nombre de fils, fil/ruban ; grillage ursus : hauteur ; barbelé ; filet mobile) ; longueur calculée ; état. Plus tard : électrificateurs et circuits (quels tronçons dépendent de quel poste), mesures de tension géolocalisées, entretien et coûts |
| Observations & tâches | observation géolocalisée (photo, note vocale, catégorie), rattachable à un tronçon de clôture, une parcelle, un animal… → tâche (à faire, assignée, faite) → coût (temps, matériel, fournitures) |
| Troupeaux | animaux (n° d'identification, espèce, race, sexe, filiation), lots, mouvements, registre d'élevage ; lecture des boucles au bâton RFID (Web Serial) |
| Reproduction | lutte, échographie, carnet d'agnelage / chevrotage, sevrage |
| Santé | traitements, vaccins, ordonnances, **délais d'attente lait et viande avec alertes** (essentiel quand tout le lait part en fromagerie) |
| Pâturage | rotations, entrée/sortie des lots par paddock, jours de repos, chargement, hauteur d'herbe |
| Lait & fromagerie | traite (volumes), lots de fabrication (lait utilisé, recette, affinage), traçabilité lot → lait → animaux, relevés sanitaires (PMS : températures, nettoyage) |
| Ventes directes | ventes à la ferme et sur les marchés (hors-ligne), stock de fromages par lot, récapitulatif par jour/marché. ⚠ Un logiciel d'encaissement peut être soumis à une obligation de certification (anti-fraude TVA) : **à vérifier avant de construire cette partie** |
| Stocks & alimentation | articles, entrées/sorties, inventaires, recettes de mélanges/rations, préparations qui consomment les ingrédients et produisent l'aliment |
| Cultures | interventions (labour, semis, fertilisation, traitements), récoltes qui alimentent les stocks |
| Matériel | équipements, compteurs d'heures, entretiens, réparations, coûts, coût de revient horaire |
| Gestion | achats, trésorerie, coûts et marges par atelier (ex. ovin viande / caprin lait / fromagerie), **liens avec le logiciel comptable** (§13) |

Position sur la comptabilité : on ne refait pas la comptabilité légale. On fournit à la compta des données justes, sans double saisie, et on fait l'analyse de gestion.

## 8. Synchronisation hors-ligne

1. Chaque saisie est enregistrée **d'abord dans l'appareil**, puis placée dans une **file d'attente d'envoi**.
2. Dès qu'il y a du réseau, l'appli envoie la file, puis récupère les nouveautés.
3. **Conflits** : les événements s'ajoutent et ne peuvent pas entrer en conflit. Pour une fiche modifiée par deux personnes hors-ligne : la dernière modification l'emporte, l'autre reste dans l'historique, un conflit sur un champ important est signalé.
4. **Photos** compressées dans le téléphone, envoyées en dernier, reprise automatique en cas de coupure.
5. **Toujours visible** : « 3 saisies en attente d'envoi », « dernière synchro il y a 2 h ».
6. **Carte hors-ligne** : bouton « Télécharger la carte de ma ferme ».

Bonus : une coupure internet ou électrique chez l'hébergeur ne bloque pas les utilisateurs.

## 9. Règles d'ergonomie (« facile pour tous »)

- Action courante en **3 touches maximum** depuis l'accueil.
- **Gros boutons** (≥ 56 px), icône + mot, utilisables avec des gants ou les mains sales.
- **Contraste fort**, lisible en plein soleil ; taille du texte réglable.
- **Pré-remplir** : date = maintenant, lieu = GPS, lot = le dernier utilisé.
- **Photo et note vocale** plutôt que du texte à taper.
- Pas de « Êtes-vous sûr ? » : on enregistre, et un bouton **Annuler** reste disponible quelques secondes.
- **Vocabulaire paysan**, jamais de jargon informatique.
- **Mode simple / mode complet**.
- Utilisable à une main sur smartphone.
- **Testé par de vrais utilisateurs** peu à l'aise avec l'informatique avant chaque version.
- Les règles détaillées validées sur maquette (couleurs, tailles, composants, parcours) sont reportées dans `docs/INTERFACE.md` (voir §11, « Maquettes visuelles »).

## 10. Sécurité, accès et sauvegardes

- **HTTPS obligatoire partout, y compris en test** : l'appli hors-ligne (PWA, service worker) ne fonctionne qu'en HTTPS.
- **Chaîne d'accès** : internet → reverse proxy (seul point exposé, il gère le HTTPS et les certificats) → VM placée dans un réseau isolé dédié, qui n'accepte le trafic web que depuis le proxy. La VM ne peut pas ouvrir de connexions vers le reste du réseau local, sauf le strict nécessaire (sauvegardes, DNS, mises à jour).
- **Production** : accessible publiquement en HTTPS. Les téléphones de toutes les fermes doivent pouvoir synchroniser **sans VPN**.
- **Test** : même chaîne, mais restreinte au réseau local et au VPN de l'administrateur.
- **Administration** (SSH, hyperviseur) : jamais exposée sur internet, uniquement depuis le réseau d'administration ou le VPN.
- Django ne fait confiance aux en-têtes transmis par le proxy (`X-Forwarded-*`) **que s'ils viennent de l'adresse du proxy**.
- Comptes personnels, rôles et droits par exploitation ; protection contre les tentatives de connexion répétées.
- La base de données n'est jamais exposée.
- Secrets hors du code (fichier `.env`, jamais publié). Aucune donnée réelle de ferme dans le dépôt.
- Sauvegardes « 3-2-1 » : dump PostgreSQL quotidien + sauvegarde de la VM + une copie hors site. Restauration testée.
- Snapshot de la VM avant chaque mise à jour.
- Plateforme multi-fermes = hébergement de données d'autres exploitants → RGPD (conditions d'utilisation, export et suppression des données) avant d'ouvrir à d'autres fermes.

## 11. Organisation du travail

Dépôt GitHub unique et public : `champlibre-agri/champ-libre`.

```
backend/    serveur Django (API)
frontend/   appli PWA (Vue)
deploy/     docker-compose, Caddy, scripts d'installation et de sauvegarde
docs/       architecture, glossaire, interface, guides
```

- **Cycle** : Claude code une fonctionnalité sur une branche → *Pull Request* avec résumé et « Comment tester » → tests automatiques → le mainteneur teste sur la VM de test → validation → fusion dans `main`.
- Claude n'a pas d'accès aux serveurs : il pousse sur GitHub, la VM récupère le code.
- **VM de test** d'abord ; plus tard une VM de production séparée.
- Versions numérotées et `CHANGELOG.md`.
- Les règles de travail détaillées sont dans `CLAUDE.md`.
- Les détails d'infrastructure du mainteneur sont conservés hors du dépôt public.

**Maquettes visuelles (artefacts Claude)**
- **Rôle** : seulement *voir* l'apparence et l'ergonomie d'un écran avant de le coder, et l'essayer sur téléphone. Aucune maquette n'entre dans le dépôt : structure, fonctionnel **et visuel final** passent par GitHub et la VM de test.
- **Fin de vie** : une maquette s'arrête dès que son écran tourne sur la VM de test. C'est alors la VM qui fait référence ; les retouches suivantes se font dans GitHub, plus dans la maquette.
- **Ce qui reste** : les règles validées sont reportées dans `docs/INTERFACE.md` (complète le §9). Une capture de la maquette validée peut accompagner la Pull Request de l'écran concerné.
- **Données inventées uniquement**, comme dans le dépôt.
- **Ordre** : les parcours (ordre des écrans, nombre de touches, taille des boutons) se maquettent tout de suite ; l'apparence fine se dessine dans le style de la bibliothèque de composants retenue (§16).

**Langues**
- Interface : français d'abord, via des fichiers de traduction (aucun texte en dur).
- Documentation, descriptions de Pull Request, messages de commit : français.
- Code (noms de variables, fonctions, modèles, tables) et commentaires techniques : anglais. Correspondances dans `docs/GLOSSAIRE.md`.

### Conversations Claude

- **Superviseur** (conversation principale du Projet Claude) : architecture, décisions, feuille de route, prompts des autres conversations, relecture.
- **Conversations spécialisées**, toujours ouvertes dans le même Projet Claude : installation serveur, puis une conversation par module ou fonctionnalité.
- Toute décision importante est inscrite au §15.

| Travail | Modèle | Réflexion |
|---|---|---|
| Superviseur : décisions, architecture, prompts | Opus 5.5 | élevée |
| Installation de la VM | Opus 5.5 | moyenne |
| Figer le modèle de données et la synchro (une séance avant la phase 1) | Fable 5.2 | élevée |
| Développement courant | Opus 5.5 | moyenne, élevée si complexe |
| Bug qui résiste après 2 essais | Fable 5.2 | élevée |
| Petites questions, textes | Sonnet 5.5 | faible |

## 12. Feuille de route

| Phase | Contenu | But |
|---|---|---|
| 0 — Fondations | dépôt, VM de test, squelette (Docker, Django, PWA, PostGIS), comptes, déploiement, sauvegardes, accès de test HTTPS via le reverse proxy (réseau local + VPN) | Une page « Bonjour » ouverte depuis le téléphone |
| 1 — Carte, clôtures & observations | carte avec fonds IGN, import des parcelles Telepac, **tracé des clôtures avec longueur calculée**, observation géolocalisée (photo, catégorie, note vocale) rattachée à un tronçon/une parcelle, tâches, **hors-ligne + synchro** | Premier outil utile au quotidien ; valide les briques difficiles |
| 2 — Troupeaux & pâturage | animaux (import depuis le logiciel de troupeau existant), lots, mouvements, agnelage/chevrotage, santé + délais d'attente, paddocks et rotations, lecture bâton RFID par Web Serial | Cœur élevage |
| 3 — Stocks, aliments, entretien des clôtures | articles, mouvements, recettes de mélanges ; électrificateurs, circuits, mesures de tension, entretien | |
| 4 — Lait, fromagerie & ventes | traite, fabrications, lots, traçabilité, PMS, ventes ferme et marchés | |
| 5 — Matériel & cultures | entretiens, coûts, interventions, récoltes | |
| 6 — Gestion | trésorerie, coûts par atelier, échanges avec le logiciel comptable | |
| 7 — Appli Android empaquetée | Capacitor (+ plugin Bluetooth natif si Web Serial ne convient pas pour le bâton) | Seulement si besoin réel |

## 13. Cohabitation avec les outils existants

Principe : Champ Libre **remplace progressivement**, il ne casse rien. Tant qu'un module n'est pas prêt et éprouvé, l'outil actuel reste la référence.

- **Logiciel de troupeau** (ex. Oviweb) : reste l'outil des déclarations officielles tant que nécessaire. En phase 2 : importer la liste des animaux (format d'export à étudier) pour ne rien retaper.
- **Logiciel de parcelles** (ex. Mes Parcelles) : continue pendant la transition. Parcelles importées depuis l'export Telepac (formats ouverts).
- **Comptabilité** (ex. Isacompta) — échange dans les deux sens, sans double saisie :
  - **vers la compta** : l'appli produit un fichier d'écritures (ventes ferme/marchés, achats saisis) au format tableur, importable par les logiciels qui le permettent (Isacompta propose un import « tableur universel ») ;
  - **depuis la compta** : import du **FEC** (fichier des écritures comptables, export standard de tout logiciel comptable français) pour l'analyse de gestion par atelier.
  - Détails à caler avec un vrai export en phase 6.
- **Bâton RFID** : bâton de la ferme pilote identifié, Allflex RS320 (série V2) avec module Bluetooth CM301. Il fonctionne très probablement en Bluetooth classique, profil port série (SPP), et non en mode clavier. Piste principale, **à confirmer par un test réel** : l'API Web Serial, que Chrome sur Android sait utiliser avec les appareils Bluetooth série appairés ; l'appli web lit alors le bâton directement. Limites : Chrome (ou Edge) sur Android uniquement, ni Firefox ni iPhone ; bâton à appairer d'abord dans les réglages Android ; HTTPS obligatoire. Repli : Capacitor + plugin Bluetooth natif. Une page de test statique (aucune donnée envoyée) pourra être servie par GitHub Pages.
- **Tablette** : choisir un modèle Android **avec GPS** (beaucoup de tablettes Wi-Fi seules n'en ont pas), idéalement 4G, écran lisible en extérieur, robuste.

## 14. Existant dont s'inspirer

- **farmOS** (libre, GPL, Drupal/PHP) : modèle « fiches + événements » dont on s'inspire.
- **Ekylibre** (libre, français, Ruby on Rails) : ERP agricole complet avec comptabilité, commercialisé sur abonnement ; puissant mais complexe.
- **Ce qui distingue Champ Libre** : simplicité radicale, hors-ligne au champ, petits ruminants + fromagerie fermière + vente directe.

## 15. Journal des décisions

| Date | Décision |
|---|---|
| sept. 2026 | Plateforme centrale gérée par le mainteneur pour plusieurs fermes |
| sept. 2026 | Premier module : observations géolocalisées + carte |
| 2026-12-01 | Une seule appli web installable (PWA), hors-ligne d'abord ; Android empaqueté plus tard si besoin |
| 2026-12-01 | PostgreSQL + PostGIS (au lieu de MariaDB) |
| 2026-12-01 | Django + Vue 3, monolithe modulaire, Docker Compose, Debian 13 |
| 2026-12-01 | Claude code et pousse sur GitHub ; la VM récupère le code |
| 2026-12-01 | Licence AGPL-3.0-or-later |
| 2026-12-01 | Pas de comptabilité légale : échanges avec le logiciel comptable (export tableur, import FEC) |
| 2026-12-01 | Tracé des clôtures avancé en phase 1 |
| 2026-12-02 | Nom : Champ Libre ; organisation GitHub `champlibre-agri`, dépôt public `champ-libre` |
| 2026-12-02 | Le HTTPS est géré par le reverse proxy existant ; Caddy dans la VM sert d'aiguillage interne (HTTPS automatique seulement en installation autonome) |
| 2026-12-02 | Production exposée publiquement via le reverse proxy, VM dans un réseau isolé dédié ; pas de VPN imposé aux utilisateurs |
| 2026-12-02 | Test : même chaîne HTTPS, restreinte au réseau local + VPN |
| 2026-12-02 | Code en anglais ; interface, documentation et Pull Requests en français |
| 2026-12-02 | Détails d'infrastructure du mainteneur hors du dépôt public |
| 2026-12-02 | Bâton RFID : Web Serial (Chrome Android) en piste principale, Capacitor + plugin natif en repli — à confirmer par test terrain |
| 2026-12-13 | Maquettes visuelles en artefact Claude (données inventées, jetables) pour valider l'apparence et l'ergonomie ; tout le code (structure, fonctionnel et visuel final) passe par GitHub et la VM de test. Les règles validées sont reportées dans `docs/INTERFACE.md` (règles détaillées au §11) |

## 16. Questions ouvertes

- Logiciel du reverse proxy existant (pour préparer sa configuration).
- Lecture du bâton RFID par Web Serial : à confirmer par un test terrain ; format exact des numéros transmis.
- Formats d'export disponibles dans les logiciels de troupeau et de parcelles.
- Régime de TVA (impact sur la partie ventes / encaissement).
- Bibliothèque de composants Vue (boutons, listes, formulaires prêts à l'emploi) : à choisir avant de dessiner l'apparence fine des maquettes ; elle doit permettre les règles du §9 (gros boutons, contraste fort, usage à une main).

## Glossaire (pour les non-informaticiens)

- **PWA** : site web qui s'installe comme une appli sur le téléphone et fonctionne sans réseau.
- **API** : la « porte de service » du serveur, par laquelle l'appli envoie et reçoit les données.
- **Base de données** : l'endroit où toutes les informations sont rangées.
- **PostGIS** : extension qui permet à la base de données de comprendre les cartes.
- **Docker** : des boîtes standardisées dans lesquelles tourne chaque morceau du logiciel.
- **Reverse proxy** : la porte d'entrée unique depuis internet ; elle vérifie le HTTPS puis transmet à la bonne machine.
- **Git / GitHub** : l'historique de toutes les modifications du code / le site qui l'héberge.
- **Pull Request** : proposition de modification, testée et validée avant d'être intégrée.
- **FEC** : fichier des écritures comptables, format standard exporté par tout logiciel de comptabilité français.
- **Synchronisation** : échange des saisies entre le téléphone et le serveur.
- **Maquette** : image cliquable d'un écran, sans vrai fonctionnement, pour juger l'apparence et la facilité d'usage avant de coder.
- **Bibliothèque de composants** : jeu de boutons, listes et formulaires prêts à l'emploi qui donne son apparence à l'appli.
