import pytest
from parking.models import ParkingLot
from parking.serializers import ParkingLotSerializer


@pytest.mark.django_db
def test_parkinglot_serializer():
    parking = ParkingLot.objects.create(name="Lot X", location="Nice")
    data = ParkingLotSerializer(parking).data
    assert data["name"] == "Lot X"
