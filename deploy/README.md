# Installer Champ Libre sur une machine

Guide pour une machine Debian 13 placée derrière un reverse proxy qui gère déjà le HTTPS. Toutes les commandes se tapent dans le dossier du projet, sur cette machine.

**Avant de commencer :** Docker et son module Compose doivent être installés ([guide officiel pour Debian](https://docs.docker.com/engine/install/debian/)).

## 1. Récupérer le code

```sh
git clone https://github.com/champlibre-agri/champ-libre.git
cd champ-libre
```

## 2. Remplir la configuration

```sh
cp deploy/.env.example deploy/.env
chmod 600 deploy/.env
nano deploy/.env
```

`chmod 600` rend le fichier illisible pour les autres comptes de la machine. Chaque ligne est expliquée dans le fichier. À remplir :

| Ligne | Valeur |
|---|---|
| `DJANGO_SECRET_KEY` | le résultat de `openssl rand -hex 32` |
| `POSTGRES_PASSWORD` | un **autre** résultat de la même commande |
| `DJANGO_ALLOWED_HOSTS` | le nom de domaine de l'appli |
| `HTTP_BIND` | `0.0.0.0`, pour que le reverse proxy puisse joindre la machine |
| `TRUSTED_PROXIES` | l'adresse du reverse proxy, suivie de `/32` |
| `ADMIN_RANGES` | les adresses autorisées à ouvrir la page d'administration |

> **⚠ Pare-feu.** Docker passe **au-dessus** du pare-feu `ufw` de la machine : un port ouvert par Docker reste joignable même si `ufw` l'interdit. C'est donc le pare-feu du **réseau** qui doit n'autoriser que le reverse proxy à joindre le port 8080.

## 3. Démarrer

```sh
docker compose -f deploy/compose.yaml up -d --build --wait
```

La première fois, compte plusieurs minutes. Résultat attendu : trois lignes `Healthy` ou `Started` (`db`, `backend`, `web`).

## 4. Vérifier

```sh
sh deploy/verifier.sh
```

Résultat attendu : trois lignes qui commencent par `OK`.

## 5. Créer le premier compte

```sh
docker compose -f deploy/compose.yaml exec backend python manage.py createsuperuser
```

Le mot de passe doit faire au moins 12 caractères. Il ne s'affiche pas pendant que tu le tapes, c'est normal. Les comptes suivants se créent depuis la page `/admin/`.

## 6. Contrôler depuis l'extérieur

1. Sur le téléphone, ouvre `https://` suivi du nom de domaine. Résultat attendu : « Bonjour », puis « oui » sur les quatre lignes. La ligne « Marche sans réseau » peut demander quelques secondes.
2. Active le mode avion et recharge la page. Résultat attendu : elle s'ouvre encore, avec « Pas de réseau » en jaune.
3. Depuis un appareil qui n'est **pas** dans `ADMIN_RANGES`, ouvre `/admin/`. Résultat attendu : page introuvable. Si la page de connexion s'affiche, `TRUSTED_PROXIES` ou `ADMIN_RANGES` est mal réglé : corrige avant d'aller plus loin.

## Mettre à jour

Fais d'abord un instantané (snapshot) de la machine, puis :

```sh
git pull
docker compose -f deploy/compose.yaml up -d --build --wait
sh deploy/verifier.sh
```

## Arrêter

```sh
docker compose -f deploy/compose.yaml down
```

Les données sont conservées. **Ne jamais ajouter `-v`** à cette commande : cela effacerait la base de données.

## Pas encore prévu

- La sauvegarde quotidienne de la base : à mettre en place **avant** d'y saisir de vraies données.
- L'installation sans reverse proxy, où Champ Libre gère lui-même le HTTPS.
