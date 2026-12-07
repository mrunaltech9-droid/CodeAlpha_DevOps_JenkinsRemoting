#!/usr/bin/env sh
set -eu

if [ -f .env ]; then
  echo "[INFO] .env already exists. Skipping creation."
  exit 0
fi

ADMIN_PW="$(python3 -c 'import secrets; print(secrets.token_urlsafe(18))')"
cp .env.example .env
sed -i "s/CHANGE_ME_STRONG_ADMIN_PASSWORD/${ADMIN_PW}/" .env
echo "[OK] Generated .env with a randomized JENKINS_ADMIN_PASSWORD."
echo "[NEXT] Start controller first, retrieve JNLP agent secrets from Manage Jenkins -> Nodes, and update .env."
