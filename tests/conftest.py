import pytest

from transport_catalog.catalog import RouteCatalog
from transport_catalog.models import TransportRoute


@pytest.fixture
def catalog():
    return RouteCatalog()

@pytest.fixture
def route():
    return TransportRoute(
        id="00000001",
        name="Автобус №30",
        category="автобус",
        opening_year=2010,
        route_from="Москва",
        route_to="Химки",
        km=20.5
    )

@pytest.fixture
def filled_catalog(catalog, route):

    catalog.add(route)
    
    route_2 = TransportRoute(
        id="00000002",
        name="Автобус №23",
        category="автобус",
        opening_year=2008,
        route_from="Москва",
        route_to="Красногорск",
        km=23
    )
    route_3 = TransportRoute(
        id="00000003",
        name="Трамвай №6",
        category="трамвай",
        opening_year=2011,
        route_from="Москва",
        route_to="Люберцы",
        km=24
    )
    
    catalog.add(route_2)
    catalog.add(route_3)

    return catalog