#!/bin/bash
set -e

echo "🔎 Vérification des prérequis..."
command -v docker >/dev/null 2>&1 || { echo >&2 "Docker n'est pas installé. Abandon."; exit 1; }
command -v docker-compose >/dev/null 2>&1 || { echo >&2 "Docker Compose n'est pas installé. Abandon."; exit 1; }
command -v certbot >/dev/null 2>&1 || { echo >&2 "Certbot n'est pas installé. Abandon."; exit 1; }
command -v git >/dev/null 2>&1 || { echo >&2 "Git n'est pas installé. Abandon."; exit 1; }

echo "📂 Clonage du dépôt..."
cd $HOME
git clone https://github.com/acapai/parking_app.git || echo "Répertoire déjà cloné"
cd parking_app

echo "⚙️ Configuration des variables d'environnement..."
if [ ! -f env ]; then
  cp env.sample env
  echo "Veuillez modifier le fichier 'env' avec les valeurs adaptées."
else
  echo "Le fichier 'env' existe déjà."
fi

echo "🔑 Création des certificats SSL avec Certbot..."
sudo apt update && sudo apt install -y certbot certbot-python
sudo certbot

echo "🛠️ Mise à jour de la configuration Nginx..."
chmod +x update_nginx_conf.sh
./update_nginx_conf.sh

echo "🚀 Lancement de la stack Docker..."
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build

echo "👤 Créez un superuser (si nécessaire) avec:"
echo "   docker exec -it parking_backend python manage.py createsuperuser"

echo "✅ Déploiement terminé !"
