from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models
from django.contrib.gis.db import (
    models as gis_models,
)  # en plus de from django.db import models


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email obligatoire")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)  # ✅ Hash du mot de passe
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    username = models.CharField(max_length=10, unique=False)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]
    objects = CustomUserManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class ParkingLot(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    position = gis_models.PointField(srid=4326, null=True)
    city = models.ForeignKey(
        "City",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="parking_lots",
    )

    def save(self, *args, **kwargs):
        # Si une position est fournie, on essaie de trouver la ville contenant ce point
        if self.position:
            # L'opérateur __contains vérifie si le polygone de la ville contient le point
            matching_city = City.objects.filter(
                geom__contains=self.position
            ).first()
            if matching_city:
                self.city = matching_city
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ParkingSpot(models.Model):
    id = models.AutoField(primary_key=True)
    number = models.IntegerField()
    available = models.BooleanField(default=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    parking_lot = models.ForeignKey(
        ParkingLot, on_delete=models.CASCADE, related_name="spots"
    )

    def __str__(self):
        return f"Spot {self.number} - {self.parking_lot.name}"


class Reservation(models.Model):
    id = models.AutoField(primary_key=True)
    date = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="reservations"
    )
    parking_spot = models.ForeignKey(
        ParkingSpot, on_delete=models.CASCADE, related_name="reservations"
    )


class City(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    country = models.CharField(max_length=100)
    geom = gis_models.PolygonField(srid=4326)

    def __str__(self):
        return f"{self.name} ({self.postal_code})"
