# Règles d'interface

Ce document complète le §9 de l'[architecture](ARCHITECTURE.md). Il rassemble les règles **validées sur maquette** : elles s'appliquent à tous les écrans de l'appli. Une fois un écran en service sur la VM de test, c'est lui qui fait référence ; on met alors ce document à jour si une règle change.

**Origine :** maquette « nouvelle observation », testée et validée par le mainteneur le 14 décembre 2026. Les améliorations de détail seront décidées en essayant la première vraie version.

## Principes

- **3 touches maximum** depuis l'accueil pour une action courante.
- **Tutoiement**, phrases courtes, vocabulaire paysan. Exemple : « Qu'as-tu vu ? » plutôt que « Sélectionnez une catégorie ».
- **Une action principale par écran**, en vert plein, plus grosse que le reste.
- **Icône + mot**, jamais une icône seule.
- **Jamais la couleur seule** pour porter une information : toujours un mot ou une icône avec.
- **Facultatif = écrit « (facultatif) »**. On peut toujours enregistrer sans remplir ces champs.

## Police et tailles de texte

Police **Atkinson Hyperlegible** (libre, dessinée pour les personnes malvoyantes), graisses 400 et 700. Elle est livrée avec l'appli et non chargée depuis un site extérieur : elle marche ainsi sans réseau, et aucun visiteur n'est signalé à un tiers.

| Usage | Taille |
|---|---|
| Titre de l'écran | 26 à 30 px, gras |
| Action principale | 24 à 28 px, gras |
| Gros bouton, catégorie | 21 px, gras |
| Titre de rubrique | 19 px, gras |
| Texte courant | 16 à 18 px |
| Minimum absolu | 14 px (étiquettes seulement) |

Les tailles sont écrites en `rem` dans le code, pour suivre la taille de texte réglée par l'utilisateur.

## Couleurs

| Rôle | Fond | Texte ou trait |
|---|---|---|
| Écran | `#FFFFFF` | `#111611` |
| Texte secondaire | | `#4A544B` |
| Action principale | `#1E6B35` (vert foncé) | `#FFFFFF` |
| Tout va bien, information | `#E6F1E8` (vert très clair) | `#14502A` |
| À envoyer, en attente | `#FFF1C2` (jaune clair) | `#5C4300` |
| Compteur, repère sur la carte | `#F5B800` (jaune) | `#111611` |
| Bouton secondaire, carte de liste | `#F4F7F3` | `#111611`, bordure `#C9D3C9` |
| Eau, position GPS | | `#1F5FBF` (bleu) |

- Le **vert foncé** est réservé aux actions et à ce qui est validé.
- Le **jaune** est réservé à ce qui attend : saisies à envoyer, tâches à faire.
- Contraste texte/fond : au moins 4,5:1.

## Boutons

- **Au moins 56 px de haut**, espacés d'au moins 8 px.
- Bouton « Enregistrer » : 72 px, sur toute la largeur, **en bas de l'écran**, sous le pouce.
- Grandes tuiles (accueil, catégories) : deux colonnes, environ 100 à 126 px de haut.
- Coins arrondis : 14 à 22 px.

> **Écart à corriger lors du codage :** sur la maquette, les boutons « Retour » et « Annuler » font 52 px, « Changer » et les étiquettes de problème 48 px. Dans l'appli, ils passent à 56 px : c'est la règle qui compte.

## Éléments communs à tous les écrans

- **En haut à gauche** : nom de la ferme, puis titre de l'écran. Sur les écrans suivants, bouton « Retour » écrit en toutes lettres.
- **En haut à droite** : l'état de l'envoi, toujours visible.
  - vert : « Tout est envoyé, il y a 2 h » ;
  - jaune : « 1 en attente, pas de réseau ».
- **Après un enregistrement** : retour à l'accueil avec un encadré vert qui résume la saisie et un bouton **Annuler** disponible une dizaine de secondes. Jamais de « Êtes-vous sûr ? ».
- **Dans les listes** : étiquette jaune « À envoyer » sur ce qui n'est pas encore parti.

## Parcours « nouvelle observation »

| Écran | Contenu | Touche |
|---|---|---|
| 1. Accueil | Grand bouton « Noter une observation », puis Carte, Tâches (avec compteur), Troupeaux, Clôtures, et les dernières observations | 1 : « Noter une observation » |
| 2. Qu'as-tu vu ? | Position GPS (avec sa précision) et heure déjà remplies. Six catégories : Clôture ; Animal ; Eau, abreuvoir ; Herbe, pâture ; Bâtiment, matériel ; Autre | 2 : la catégorie |
| 3. Détails | Élément le plus proche déjà proposé, avec « Changer » ; problème (facultatif) ; Photo ; Note vocale ; case « À réparer » qui crée une tâche | 3 : « Enregistrer » |
| 4. Enregistré | Accueil avec l'encadré vert et « Annuler » | |

Problèmes proposés pour une clôture : fil cassé, piquet tombé, isolateur cassé, tension faible, herbe sur le fil. Ces listes sont des **données**, modifiables sans toucher au code.
