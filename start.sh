#!/bin/bash
echo "🔧 Démarrage du projet Parking (Docker build + run)"
docker compose build --no-cache
docker compose up --build -d

echo "⏳ Attente de la disponibilité de la base de données..."
sleep 5
# On applique les migrations existantes
docker compose exec backend python manage.py migrate