# Glossaire métier français ↔ anglais

L'interface et la documentation sont en français ; le code est en anglais. Ce tableau fixe la traduction de chaque terme métier pour que tout le monde nomme les choses de la même façon. À compléter dès qu'un nouveau terme apparaît dans le code.

## Socle

| Français | Code (anglais) | Remarque |
|---|---|---|
| exploitation, ferme | `farm` | toute donnée métier y est rattachée |
| utilisateur | `user` | |
| rôle | `role` | associé, salarié, stagiaire, vétérinaire, comptable… |
| appareil | `device` | téléphone, tablette, ordinateur |
| fiche | `asset` | une « chose » suivie dans le temps |
| événement | `event` | ce qui arrive à une fiche ; immuable |
| date de l'événement | `occurred_at` | quand c'est arrivé |
| date de saisie | `recorded_at` | quand c'est enregistré |
| à compléter | `needs_completion` | élément créé à la volée sur le terrain |
| synchronisation | `sync` | |
| file d'attente d'envoi | `outbox` | saisies pas encore envoyées au serveur |

## Carte, terrain et clôtures

| Français | Code (anglais) | Remarque |
|---|---|---|
| parcelle | `plot` | |
| îlot (PAC) | `block` | regroupement de parcelles |
| paddock | `paddock` | |
| point d'eau | `water_point` | |
| bâtiment | `building` | |
| clôture | `fence` | |
| tronçon de clôture | `fence_segment` | portion tracée sur la carte |
| électrificateur | `energizer` | |
| mesure de tension | `voltage_reading` | |
| observation | `observation` | |
| tâche | `task` | |

## Élevage

| Français | Code (anglais) | Remarque |
|---|---|---|
| animal | `animal` | |
| lot (d'animaux) | `group` | |
| espèce | `species` | ovin, caprin… |
| race | `breed` | |
| numéro d'identification | `official_id` | numéro de boucle |
| mouvement | `movement` | entrée, sortie, changement de lot |
| lutte | `mating` | |
| échographie | `pregnancy_scan` | |
| mise bas | `birth` | |
| agnelage | `lambing` | mise bas des brebis |
| chevrotage | `kidding` | mise bas des chèvres |
| sevrage | `weaning` | |
| pesée | `weighing` | |
| traitement, soin | `treatment` | |
| ordonnance | `prescription` | |
| délai d'attente | `withdrawal_period` | lait et viande |
| rotation de pâturage | `grazing_rotation` | |

## Lait, fromagerie, ventes, stocks

| Français | Code (anglais) | Remarque |
|---|---|---|
| traite | `milking` | |
| fabrication | `production_batch` | lot de fabrication fromagère |
| affinage | `ripening` | |
| vente | `sale` | |
| article (de stock) | `item` | |
| mouvement de stock | `stock_movement` | |
| recette (de mélange) | `recipe` | |
| atelier | `enterprise` | ovin viande, caprin lait, fromagerie… |
