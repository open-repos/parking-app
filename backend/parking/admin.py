from django.contrib import admin
from .models import City, ParkingLot, ParkingSpot, Reservation, User
from django.contrib.gis.admin import GISModelAdmin


@admin.register(City)
class CityAdmin(GISModelAdmin):
    list_display = ("name", "postal_code", "country")
    search_fields = ("name", "postal_code")


@admin.register(ParkingLot)
class ParkingLotAdmin(GISModelAdmin):
    list_display = ("name", "city", "position")
    search_fields = ("name", "position")


admin.site.register(ParkingSpot)
admin.site.register(Reservation)
admin.site.register(User)
