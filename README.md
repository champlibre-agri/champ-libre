# Champ Libre

**Logiciel libre de gestion d'exploitation agricole, simple et utilisable hors-ligne.**

Champ Libre aide à tenir une ferme au quotidien depuis un téléphone, même sans réseau : noter une observation (piquet cassé, arbre tombé…) et la retrouver sur la carte, suivre les troupeaux, les clôtures, le pâturage, les stocks, la fromagerie… jusqu'à la gestion et aux échanges avec la comptabilité.

**Statut : tout début de construction (phase 0, fondations). Rien n'est encore utilisable.**

## Les principes

- **Simple pour tous**, même pour celles et ceux qui n'aiment pas l'informatique.
- **Marche sans réseau** : on saisit au champ, tout se synchronise au retour du réseau.
- **Rien ne se perd** : tout est historisé.
- **Vos données vous appartiennent** : export complet à tout moment, formats ouverts.
- **Libre et gratuit** : licence AGPL-3.0.

## Premier terrain

Champ Libre est développé à partir d'une ferme réelle en polyculture-élevage : brebis viande, chèvres laitières, fromagerie fermière et vente directe. Le cœur reste générique pour accueillir d'autres productions.

## Feuille de route

| Phase | Contenu |
|---|---|
| 0 | Fondations *(en cours)* |
| 1 | Carte, clôtures et observations, hors-ligne |
| 2 | Troupeaux et pâturage |
| 3 | Stocks, aliments, entretien des clôtures |
| 4 | Lait, fromagerie et ventes |
| 5 | Matériel et cultures |
| 6 | Gestion et échanges avec la comptabilité |

Le détail est dans [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Technique en bref

Appli web installable (PWA, Vue 3), serveur Django, PostgreSQL + PostGIS, déploiement avec Docker Compose. Pour l'installer : [deploy/README.md](deploy/README.md).

## Contribuer

Le projet démarre. Les règles de travail sont dans [CLAUDE.md](CLAUDE.md), le vocabulaire dans [docs/GLOSSAIRE.md](docs/GLOSSAIRE.md) et les règles d'interface dans [docs/INTERFACE.md](docs/INTERFACE.md). Les retours d'agriculteurs et d'agricultrices sont les bienvenus dans les *Issues*.

## Licence

GNU Affero General Public License v3.0 ou ultérieure : voir [LICENSE](LICENSE).
