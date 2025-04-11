# 🚗 Gestion et Réservation de Parking – Modélisation Complète 
---

## ✅ 1. Analyse du besoin métier

**Description métier** :  
Les utilisateurs doivent pouvoir sélectionner un parking, consulter les places disponibles, réserver des places de parking et gérer leurs réservations.  
Les administrateurs doivent pouvoir gérer les parkings et visualiser toutes les réservations. L'utilisateur doit être authentifié pour réaliser les réservations et gérer ses réservations.

### 🔹 Acteurs
- `Utilisateur` : utilise le service pour réserver
- `Administrateur` : gère les parkings et les réservations

### 🔹 Actions
- Sélectionner un parking
- Consulter les places disponibles
- Réserver une place
- Gérer ses réservations
- Authentification
- Gérer les parkings (Admin)
- Visualiser toutes les réservations (Admin)

### 🔹 Objets métier
- `Parking`
- `PlaceDeParking`
- `Reservation`
- `Utilisateur`

### 🔹 Contraintes
- L’utilisateur doit être authentifié pour réserver ou gérer ses réservations
- Une place ne peut pas être réservée si elle n’est pas disponible

---

## ✅ 2. Diagramme de cas d'utilisation (PlantUML)

```plantuml
@startuml
left to right direction

actor Utilisateur
actor Administrateur

rectangle "Système" {
  (Connexion)
  (Sélectionner un parking)
  (Voir les places disponibles)
  (Réserver une place)
  (Gérer ses réservations)
  (Gérer les parkings)
  (Visualiser toutes les réservations)
}

Utilisateur --> (Connexion)
Utilisateur --> (Sélectionner un parking)
Utilisateur --> (Voir les places disponibles)
Utilisateur --> (Réserver une place)
Utilisateur --> (Gérer ses réservations)

(Réserver une place) ..> (Connexion) : <<include>>
(Gérer ses réservations) ..> (Connexion) : <<include>>

Administrateur --> (Gérer les parkings)
Administrateur --> (Visualiser toutes les réservations)
@enduml

```

---

## ✅ 3. Diagramme de classes (PlantUML)

```plantuml
@startuml
class Utilisateur {
  +Integer id
  +String prenom
  +String nom
  +String email
  +String mot_de_passe_hash
}

class Parking {
  +Integer id
  +String nom
  +String localisation
}

class PlaceDeParking {
  +Integer id
  +Integer numero
  +Boolean disponible
  +Decimal prix
  +estDisponible(): boolean
}

class Reservation {
  +Integer id
  +DateTime date
}

class ServiceParking {
  +listerPlacesDisponibles(parkingId: id): List<PlaceDeParking>
}

Utilisateur "1" -- "0..n" Reservation : effectue >
Reservation "1" -- "1" Utilisateur : concerne
Reservation "1" -- "1" PlaceDeParking : porte sur >
PlaceDeParking "0..1" -- "1" Reservation : est liée à

Parking "1" *-- "1..n" PlaceDeParking : contient >

ServiceParking ..> PlaceDeParking : utilise >
ServiceParking ..> Parking : consulte >
@enduml
```

---

## ✅ 4. MCD (DBML)

```dbml
Table Utilisateur {
  id SERIAL [pk]
  username String
  prenom String
  nom String
  email String [unique, not null]
  mot_de_passe_hash String
}

Table Parking {
  id SERIAL [pk]
  nom String
  localisation String
}

Table PlaceDeParking {
  id SERIAL [pk]
  numero Integer
  disponible Boolean
  prix Decimal
  parking_id INTEGER [ref: > Parking.id]
}

Table Reservation {
  id SERIAL [pk]
  date DateTime
  utilisateur_id INTEGER [ref: > Utilisateur.id]
  place_id INTEGER [ref: > PlaceDeParking.id]
}

```

---

## ✅ 5. Modèle relationnel (en résumé)

- `Utilisateur(id,username, prenom, nom, email, mot_de_passe_hash)`
- `Parking(id, nom, localisation)`
- `PlaceDeParking(id, numero, disponible, prix, parking_id)`
- `Reservation(id, date, utilisateur_id, place_id)`

Clés étrangères :
- `PlaceDeParking.parking_id` → `Parking.id`
- `Reservation.utilisateur_id` → `Utilisateur.id`
- `Reservation.place_id` → `PlaceDeParking.id`

---

## ✅ 6. MPD – Script PostgreSQL

```sql
CREATE TABLE utilisateurs (
  id SERIAL PRIMARY KEY,
  username VARCHAR(10),
  prenom VARCHAR(100),
  nom VARCHAR(100),
  email VARCHAR(255) UNIQUE NOT NULL,
  mot_de_passe_hash TEXT
);

CREATE TABLE parkings (
  id SERIAL PRIMARY KEY,
  nom VARCHAR(255),
  localisation TEXT
);

CREATE TABLE places_de_parking (
  id SERIAL PRIMARY KEY,
  numero INTEGER,
  disponible BOOLEAN,
  prix DECIMAL,
  parking_id INTEGER REFERENCES parkings(id)
);

CREATE TABLE reservations (
  id SERIAL PRIMARY KEY,
  date TIMESTAMP,
  utilisateur_id INTEGER REFERENCES utilisateurs(id),
  place_id INTEGER REFERENCES places_de_parking(id)
);

```

---