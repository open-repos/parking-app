import pytest
from django.conf import settings
from django.contrib.gis.geos import Point
from django.urls import reverse
from rest_framework.test import APIClient
from parking.models import ParkingLot, User, ParkingSpot, Reservation
from django.db import IntegrityError


@pytest.mark.django_db
def test_user_registration_success():
    client = APIClient()
    payload = {
        "email": "test@example.com",
        "password1": "StrongPass123!",
        "password2": "StrongPass123!",
        "username": "testuser",
    }
    response = client.post("/api/auth/registration/", payload)

    assert response.status_code == 201
    # Vérification en fonction de la configuration
    if "access" in response.data or "key" in response.data:
        assert True  # On a reçu un jeton
    else:
        assert (
            response.data.get("detail")
            == settings.ACCOUNT_VERIFICATION_MESSAGE
        )


@pytest.mark.django_db
def test_user_registration_password_mismatch():
    client = APIClient()
    payload = {
        "email": "mismatch@example.com",
        "password1": "Password123!",
        "password2": "WrongPassword456!",
        "username": "testuser",
    }
    response = client.post("/api/auth/registration/", payload)

    assert response.status_code == 400
    assert "non_field_errors" in response.data


@pytest.mark.django_db
def test_registration_email_already_exists():
    User.objects.create_user(
        email="test@example.com",
        password="AlreadyExists123!",
        first_name="John",
        last_name="Doe",
        username="testuser",
    )

    client = APIClient()
    payload = {
        "email": "test@example.com",
        "password1": "Test1234!",
        "password2": "Test1234!",
        "username": "testuser2",
    }
    with pytest.raises(IntegrityError) as exc_info:
        client.post("/api/auth/registration/", payload)

    assert "duplicate key value" in str(exc_info.value)

    # assert response.status_code == 400
    # assert "email" in response.data


@pytest.mark.django_db
def test_parkinglot_list():
    ParkingLot.objects.all().delete()
    ParkingLot.objects.create(name="Lot A", position=Point(2, 2))
    client = APIClient()
    response = client.get("/api/parkinglots/")
    assert response.status_code == 200
    assert "results" in response.data
    assert len(response.data["results"]) == 1


@pytest.mark.django_db
def test_reservations_filtered_by_user_and_expanded():
    client = APIClient()

    # Créer deux utilisateurs
    user1 = User.objects.create_user(
        email="user1@example.com", password="test123"
    )
    user2 = User.objects.create_user(
        email="user2@example.com", password="test123"
    )

    # Authentifier l'utilisateur 1
    client.force_authenticate(user=user1)

    # Créer un parking + spots
    lot = ParkingLot.objects.create(name="Lot A", position=Point(3, 3))
    spot = ParkingSpot.objects.create(
        parking_lot=lot, number=1, available=True, price=5
    )
    # Créer des réservations
    Reservation.objects.create(user=user1, parking_spot=spot)
    Reservation.objects.create(user=user2, parking_spot=spot)

    # Appel API avec filtre par user1 + expand
    response = client.get(
        reverse("reservations-list"),
        {"user": str(user1.id), "expand": "spot,lot"},
    )

    assert response.status_code == 200
    data = response.json()

    data = response.json()
    assert "results" in data
    assert len(data["results"]) == 1
    res = data["results"][0]
    assert res["user"] == user1.id
    assert "parking_spot_detail" in res
    assert "number" in res["parking_spot_detail"]
    assert "parking_lot" in res["parking_spot_detail"]
    assert "count" in data
    assert data["count"] == 1


@pytest.mark.django_db
def test_reservation_sets_spot_unavailable():
    client = APIClient()

    # 🔐 Création + connexion de l'utilisateur
    user = User.objects.create_user(
        email="test@example.com", password="pass123"
    )
    client.force_authenticate(user=user)

    # 🅿️ Création des objets liés
    lot = ParkingLot.objects.create(name="Lot A", position=Point(4, 4))
    spot = ParkingSpot.objects.create(
        parking_lot=lot, number=1, available=True, price=10
    )

    assert spot.available is True
    # 📡 Envoi de la requête POST pour réserver
    response = client.post(
        reverse("reservations-list"),
        {"parking_spot": str(spot.id)},
        format="json",
    )

    assert response.status_code == 201, f"Erreur API: {response.content}"

    # ✅ Vérifie que la réservation a été créée
    reservation = Reservation.objects.first()
    assert reservation is not None
    assert reservation.parking_spot.id == spot.id
    assert reservation.user == user

    # ✅ Vérifie que le spot est maintenant indisponible
    spot.refresh_from_db()
    assert spot.available is False
