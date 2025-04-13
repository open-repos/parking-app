#!/bin/sh
set -e

if [ "$ENV" = "production" ]; then
    echo "Exécution des migrations et collecte des fichiers statiques..."
    python manage.py migrate --noinput
    python manage.py collectstatic --noinput
else
    echo "Environnement non-production, saute les migrations et la collecte statique."
fi

exec gunicorn config.wsgi:application --bind 0.0.0.0:8000
