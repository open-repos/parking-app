from django.contrib import admin
from .models import ParkingLot, ParkingSpot, Reservation, User

admin.site.register(ParkingLot)
admin.site.register(ParkingSpot)
admin.site.register(Reservation)
admin.site.register(User)
