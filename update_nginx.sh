#!/bin/bash
set -e

# Chemins
ENV_FILE=".env"
NGINX_CONF="nginx/conf.d/parking-app.conf"

# Vérifie que le fichier .env existe
if [ ! -f "$ENV_FILE" ]; then
  echo "Fichier .env non trouvé. Exécution arrêtée."
  exit 1
fi

# Charge les variables d'environnement depuis .env (en ignorant les lignes de commentaire)
export $(grep -v '^#' "$ENV_FILE" | xargs)

# Vérifie que la variable DOMAIN est définie
if [ -z "$DOMAIN" ]; then
  echo "La variable DOMAIN n'est pas définie dans le fichier .env. Exécution arrêtée."
  exit 1
fi

# Variable du placeholder dans le fichier de configuration Nginx
PLACEHOLDER="__PLACEHOLDER_DOMAIN__"

echo "Mise à jour du fichier $NGINX_CONF..."
echo "Remplacement du placeholder '$PLACEHOLDER' par '$DOMAIN'"

# Remplace toutes les occurrences du placeholder par le domaine défini dans .env
sed -i "s/$PLACEHOLDER/$DOMAIN/g" "$NGINX_CONF"

echo "Mise à jour terminée."
