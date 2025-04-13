#!/bin/bash
set -e

ENV_FILE=".env"

# Templates
NGINX_GLOBAL_TEMPLATE="nginx/nginx.template.conf"
NGINX_GLOBAL_CONF="nginx/nginx.conf"

NGINX_BACK_TEMPLATE="nginx/conf.d/parking-app.template.conf"
NGINX_BACK_CONF="nginx/conf.d/parking-app.conf"

NGINX_FRONT_TEMPLATE="frontend/nginx/default.template.conf"
NGINX_FRONT_CONF="frontend/nginx/default.conf"

PLACEHOLDER="__PLACEHOLDER_DOMAIN__"

# Vérifie le .env
if [ ! -f "$ENV_FILE" ]; then
  echo "❌ Fichier .env non trouvé. Exécution arrêtée."
  exit 1
fi

# Charge les variables d'environnement
export $(grep -v '^#' "$ENV_FILE" | xargs)

if [ -z "$DOMAIN" ]; then
  echo "❌ La variable DOMAIN n'est pas définie dans le .env."
  exit 1
fi

echo "🔧 Génération des fichiers Nginx avec le domaine '$DOMAIN'..."

# Global nginx
if [ -f "$NGINX_GLOBAL_TEMPLATE" ]; then
  cp "$NGINX_GLOBAL_TEMPLATE" "$NGINX_GLOBAL_CONF"
  echo "✅ $NGINX_GLOBAL_CONF généré depuis template."
else
  echo "⚠️ Template backend manquant : $NGINX_GLOBAL_TEMPLATE"
fi

# Backend nginx
if [ -f "$NGINX_BACK_TEMPLATE" ]; then
  cp "$NGINX_BACK_TEMPLATE" "$NGINX_BACK_CONF"
  sed -i "s/$PLACEHOLDER/$DOMAIN/g" "$NGINX_BACK_CONF"
  echo "✅ $NGINX_BACK_CONF généré depuis template."
else
  echo "⚠️ Template backend manquant : $NGINX_BACK_TEMPLATE"
fi

# Frontend nginx
if [ -f "$NGINX_FRONT_TEMPLATE" ]; then
  cp "$NGINX_FRONT_TEMPLATE" "$NGINX_FRONT_CONF"
  sed -i "s/$PLACEHOLDER/$DOMAIN/g" "$NGINX_FRONT_CONF"
  echo "✅ $NGINX_FRONT_CONF généré depuis template."
else
  echo "⚠️ Template frontend manquant : $NGINX_FRONT_TEMPLATE"
fi

echo "✨ Mise à jour terminée."
