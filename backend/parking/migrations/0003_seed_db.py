import json
from decimal import Decimal

from django.contrib.gis.geos import GEOSGeometry
from django.db import migrations


def seed_data(apps, schema_editor):
    City = apps.get_model("parking", "City")
    ParkingLot = apps.get_model("parking", "ParkingLot")
    ParkingSpot = apps.get_model("parking", "ParkingSpot")

    geojson_str = """
    {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {},
          "geometry": {
            "coordinates": [
              [
                [6.131435388317584, 45.89791530089019],
                [6.150241253126069, 45.90492911613913],
                [6.150242411457583, 45.90601236184472],
                [6.149268276750803, 45.90858445231544],
                [6.147904428310881, 45.909734668579546],
                [6.145948396682087, 45.91188894389671],
                [6.1434140371775925, 45.914661315297025],
                [6.14173026166435, 45.916262990814516],
                [6.139423595811991, 45.91745112372186],
                [6.137838556343638, 45.9180058416697],
                [6.132883299993722, 45.91875390685195],
                [6.129659985653149, 45.91882621828725],
                [6.12596454822301, 45.91882716059931],
                [6.12304683120783, 45.9177481784655],
                [6.121198713362304, 45.9163262630145],
                [6.119155567428152, 45.91504244397535],
                [6.116523911221918, 45.91388823874402],
                [6.112825181067279, 45.91050445559398],
                [6.110005035108884, 45.90873157331225],
                [6.109129831713119, 45.90649627726282],
                [6.106713688541447, 45.903108255970466],
                [6.1017920428607795, 45.90107870951252],
                [6.101225650513555, 45.896622812036355],
                [6.101910507778484, 45.89378881172274],
                [6.108587275314079, 45.889862270040794],
                [6.1134184768102955, 45.89085489076254],
                [6.1152631157702615, 45.89471167738634],
                [6.123341717104637, 45.896679541495615],
                [6.131435388317584, 45.89791530089019]
              ]
            ],
            "type": "Polygon"
          }
        }
      ]
    }
    """
    geojson_data = json.loads(geojson_str)
    geometry = geojson_data["features"][0]["geometry"]
    geometry_str = json.dumps(geometry)
    # Création de la ville d'Annecy avec son territoire (exemple geojson)
    annecy_geom = GEOSGeometry(geometry_str, srid=4326)
    annecy = City.objects.create(
        name="Annecy",
        postal_code="74000",
        country="France",
        geom=annecy_geom,
    )

    # Création des parkings sur la ville d'Annecy
    # Pour l'exemple, on fournit des positions fictives
    courrier_parking = ParkingLot.objects.create(
        name="Place des Romains",
        position=GEOSGeometry(
            "POINT(6.122089294124862 45.90789033055114)", srid=4326
        ),
        city=annecy,
    )
    romains_parking = ParkingLot.objects.create(
        name="Place hotel de ville",
        position=GEOSGeometry(
            "POINT(6.128670868384262  45.899864483686)", srid=4326
        ),
        city=annecy,
    )

    # Ajout des places de parking : 100 pour "Courrier" et 110 pour "Place des Romains"
    for num in range(1, 101):
        ParkingSpot.objects.create(
            number=num,
            available=True,
            price=Decimal("5.00"),
            parking_lot=courrier_parking,
        )

    for num in range(1, 111):
        ParkingSpot.objects.create(
            number=num,
            available=True,
            price=Decimal("5.00"),
            parking_lot=romains_parking,
        )


def unseed_data(apps, schema_editor):
    # Optionnel : Supprime la ville d'Annecy et en cascade les parkings et spots associés
    City = apps.get_model("parking", "City")
    annecy = City.objects.filter(name="Annecy").first()
    if annecy:
        annecy.delete()


class Migration(migrations.Migration):
    dependencies = [
        (
            "parking",
            "0002_city_remove_parkinglot_location_parkinglot_position_and_more",
        ),  # Remplacez par le nom de votre dernière migration
    ]

    operations = [
        migrations.RunPython(seed_data, reverse_code=unseed_data),
    ]
