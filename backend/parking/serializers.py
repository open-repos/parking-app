from rest_framework import serializers
from .models import User, ParkingLot, ParkingSpot, Reservation
from parking.utils.serializers import is_expanded


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"


class ParkingLotSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParkingLot
        fields = "__all__"


class ParkingSpotSerializer(serializers.ModelSerializer):
    parking_lot = serializers.SerializerMethodField()

    class Meta:
        model = ParkingSpot
        fields = ["id", "number", "available", "price", "parking_lot"]

    def get_parking_lot(self, obj):
        request = self.context.get("request")
        if is_expanded(request, "lot"):
            return ParkingLotSerializer(
                obj.parking_lot, context=self.context
            ).data
        return obj.parking_lot.id


class ReservationSerializer(serializers.ModelSerializer):
    parking_spot_detail = serializers.SerializerMethodField()

    class Meta:
        model = Reservation
        fields = ["id", "date", "user", "parking_spot", "parking_spot_detail"]
        read_only_fields = ["user"]

    def get_parking_spot_detail(self, obj):
        request = self.context.get("request")
        if is_expanded(request, "spot"):
            return ParkingSpotSerializer(
                obj.parking_spot, context=self.context
            ).data
        return None
