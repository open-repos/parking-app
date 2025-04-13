import pytest
from django.contrib.gis.geos import Point
from parking.models import ParkingLot


@pytest.mark.django_db
def test_parkinglot_str():
    parking = ParkingLot.objects.create(
        name="Test Parking", position=Point(0, 0)
    )
    assert parking.name == "Test Parking"
