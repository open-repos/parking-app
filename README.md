# 🚗 Parking Reservation App – Architecture Complète <!-- omit in toc -->
- [📁 Arborescence](#-arborescence)
- [Partie développement](#partie-développement)
  - [▶️ Démarrage](#️-démarrage)
  - [Contribution](#contribution)
  - [Linter](#linter)
  - [Tests](#tests)
  - [Utiles](#utiles)


Structure Fullstack Django + Vue.js + PostgreSQL + Docker + Nginx.

## 📁 Arborescence

- `backend/` : code Django
- `frontend/` : code Vue 3
- `nginx/` : config prod
- `.env` : variables d'environnements
- `docker-compose.yml` : orchestration
- `start.sh` : build + lancement

## Partie développement

### ▶️ Démarrage

Dans un premier temps il faut changer les variables d'environnements. 

```sh
#Se placer à la racine du projet
mv env.sample env
cd frontend
mv env.sample env
# Penser à modifier les variables présent dans ce fichier
```

Puis à la racine du projet éxécuter ces commandes

```bash
chmod +x start.sh
./start.sh
```

Par défaut l'application sera disponible sur : `http://localhost:5713` (si vous avez modifiez la variable $PORT_FRONTEND alors remplacer 5713 par la valeur associé à cette variable)
La partie administateur de la BDD est disponible par défaut ici: `http://localhost:8000/admin`

La documentation de l'api est disponible ici : `http://localhost:8000/api/docs/`

Vous pouvez également créer un `super user` pour la gestion de votre bdd en lançant la commande suivante:

`docker compose run backend python manage.py createsuperuser`

### Contribution

Si vous voulez modifier les modèles du backen et appliquer les modifications en BDD . Lancez la commande suivante :

```bash
docker compose exec backend python manage.py makemigrations parking
docker compose exec backend python manage.py migrate
```

### Linter 

Avant de proposer des développements penser à éxécuter ces commandes . Sinon le check concernant le lint ne passera pas :

```sh
#Pour le lint coté backend
docker compose build --no-cache lint-python
docker compose run --rm lint-python
#Pour le lint coté frontend
docker compose build --no-cache lint-prettier
docker compose run --rm lint-prettier
```

Suivant les retours , réalisé les commandes suivantes:

- Pour appliquer le linter black : `docker exec -it parking_backend black /app`
- Pour appliquer le linter frontend prettier: `docker exec -it parking_frontend npm run format`

### Tests

Il existe également un check sur les tests backend. Avant de proposer des développements pensez à relancer les tests backend pour vérifier si les développements que vous proposez ne cassent pas le code actuel.

```sh
docker compose run backend pytest
```


### Utiles

- Si vous voulez réinitialiser la base de données. Vous pouvez éxécuter la comamnde suivante :

```bash
docker compose down -v
```

- Relancez votre application en relançant le script bash :

```bash
./start.sh
```