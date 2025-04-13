# 🚗 Parking Reservation App – Architecture Complète <!-- omit in toc -->
- [📁 Arborescence](#-arborescence)
- [Partie développement](#partie-développement)
  - [▶️ Démarrage](#️-démarrage)
  - [Contribution](#contribution)
  - [Linter](#linter)
  - [Tests](#tests)
  - [Utiles](#utiles)
- [Partie production](#partie-production)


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

## Partie production

Si vous voulez déployé l'application sur votre instance de production voici la démarche à réaliser.

Avant de lancer le déploiement, assurez-vous que votre VM dispose des prérequis suivants :

-Docker & Docker Compos
-Python 3.
-Certbot et certbot-python
-Git

```sh
# Vérifier Docker et Docker Compose
docker --version && docker compose version

# Vérifier Python
python3 --version

# Vérifier Certbot
certbot --version

# Vérifier Git
git --version

```
Si l'une de ces commandes retourne une erreur, installez le package correspondant. Par exemple, pour installer Certbot :

```sh
sudo apt update && sudo apt install certbot certbot-python
```

Ensuite cloner le dépot et configurer vos variables d'environnements. 


```sh
# 📂 Cloner le dépôt: 
cd $HOME
git clone https://github.com/acapai/parking_app.git
# 📂 Se placer à la racine du projet
cd parking_app
# ⚙️ Configurer les variables d'environnement
mv env.sample env # Modifier les variables d'environnement adapté à votre instance
cd frontend
mv env.sample env # Modifier les variables d'environnement adapté à votre instance
```

Création des Certificats SSL avec Certbot

```sh
# Créer les certificats ssl avec certbot
sudo certbot # Ici créer les certificats associés à votre nom de domaine défini dans le .env
```
:warning: Attention : Adaptez les chemins vers les certificats SSL dans votre configuration Nginx si vous n'utilisez pas Certbot par défaut.

Mise à Jour de la Configuration Nginx

```sh
# Modifier le fichier nginx 
cd $HOME/parking_app
chmod +x update_nginx_conf.sh
./update_nginx_conf.sh
```

Lancement de la Stack Docker

```sh
#Se place à la racine du projet
cd $HOME/parking_app
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build

# 👤 Vous pouvez créer un superuser pour gérer le site déployé ( accès bdd )
docker exec -it parking_backend python manage.py createsuperuser

```

Il est possible d'éxécuter directement le script de déploiement `deploy.sh` qui fait toutes les étapes citées précédemment.

```sh
cd $HOME/parking_app
chmod +x deploy.sh
./deploy.sh
```