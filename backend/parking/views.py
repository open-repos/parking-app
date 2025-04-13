from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from .models import User, ParkingLot, ParkingSpot, Reservation
from .serializers import (
    UserSerializer,
    ParkingLotSerializer,
    ParkingSpotSerializer,
    ReservationSerializer,
)
from .permissions import IsAdminOrReadOnly


class DefaultPagination(PageNumberPagination):
    page_size = 5  # Nombre d'éléments par page (à adapter)
    page_size_query_param = "page_size"
    max_page_size = 50


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminOrReadOnly]


class ParkingLotViewSet(viewsets.ModelViewSet):
    queryset = ParkingLot.objects.all()
    serializer_class = ParkingLotSerializer
    pagination_class = DefaultPagination
    permission_classes = [IsAdminOrReadOnly]


class ParkingSpotViewSet(viewsets.ModelViewSet):
    serializer_class = ParkingSpotSerializer
    pagination_class = DefaultPagination
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = ParkingSpot.objects.all()
        parking_lot_id = self.request.query_params.get("parking_lot")
        available = self.request.query_params.get("available")

        if parking_lot_id:
            queryset = queryset.filter(parking_lot=parking_lot_id)

        if available == "true":
            queryset = queryset.filter(available=True)
        elif available == "false":
            queryset = queryset.filter(available=False)

        return queryset


class ReservationViewSet(viewsets.ModelViewSet):
    serializer_class = ReservationSerializer
    pagination_class = DefaultPagination

    def get_queryset(self):
        queryset = Reservation.objects.all()
        user_id = self.request.query_params.get("user")
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        return queryset

    def perform_create(self, serializer):
        reservation = serializer.save(user=self.request.user)
        reservation.parking_spot.available = False
        reservation.parking_spot.save()

    def perform_destroy(self, instance):
        # Libérer la place de parking
        spot = instance.parking_spot
        instance.delete()
        spot.available = True
        spot.save()
