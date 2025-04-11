from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet,
    ParkingLotViewSet,
    ParkingSpotViewSet,
    ReservationViewSet,
)

router = DefaultRouter()
router.register(r"users", UserViewSet)
router.register(r"parkinglots", ParkingLotViewSet)
router.register(r"parkingspots", ParkingSpotViewSet, basename="parkingspot")
router.register(r"reservations", ReservationViewSet, basename="reservations")

urlpatterns = router.urls
