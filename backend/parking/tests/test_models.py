import pytest
from parking.models import ParkingLot


@pytest.mark.django_db
def test_parkinglot_str():
    parking = ParkingLot.objects.create(name="Test Parking", location="City")
    assert parking.name == "Test Parking"
