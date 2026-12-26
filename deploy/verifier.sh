#!/bin/sh
# SPDX-License-Identifier: AGPL-3.0-or-later
# Vérifie une installation depuis la machine elle-même.
# Usage : sh deploy/verifier.sh [adresse]     (défaut : http://localhost:8080)
set -u
base="${1:-http://localhost:8080}"
failed=0

check() {
    label="$1" expected="$2" path="$3"
    got=$(curl -s -o /dev/null --max-time 10 -w '%{http_code}' "$base$path")
    if [ "$got" = "$expected" ]; then
        echo "OK      $label"
    else
        echo "ERREUR  $label (réponse $got au lieu de $expected)"
        failed=1
    fi
}

check "La page Bonjour s'ouvre" 200 /
check "Le serveur, la base et les cartes répondent" 200 /api/health
check "La page d'administration est fermée à cette machine" 404 /admin/login/
exit "$failed"
