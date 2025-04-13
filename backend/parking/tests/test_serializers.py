import pytest
from django.contrib.gis.geos import Point
from parking.models import ParkingLot
from parking.serializers import ParkingLotSerializer


@pytest.mark.django_db
def test_parkinglot_serializer():
    parking = ParkingLot.objects.create(name="Lot X", position=Point(1, 1))
    data = ParkingLotSerializer(parking).data
    assert data["name"] == "Lot X"
