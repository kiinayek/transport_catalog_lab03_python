import pytest

from transport_catalog.exceptions import WrongRouteError
from transport_catalog.models import TransportRoute


def test_valid_route():
    route = TransportRoute(
        id="00000001",
        name="Автобус №30",
        category="автобус",
        opening_year=2010,
        route_from="Москва",
        route_to="Химки",
        km=20.5
    )
    assert route.id == "00000001"
    assert route.name == "Автобус №30"
    assert route.category == "автобус"
    assert route.opening_year == 2010
    assert route.route_from == "Москва"
    assert route.route_to == "Химки"
    assert route.km == 20.5

@pytest.mark.parametrize("invalid_id", ["", " ", 123])
def test_invalid_id(invalid_id):
    with pytest.raises(WrongRouteError):
        TransportRoute(
            id=invalid_id,
            name="Автобус №30",
            category="автобус",
            opening_year=2010,
            route_from="Москва",
            route_to="Химки",
            km=20.5
        )

@pytest.mark.parametrize("invalid_name", ["", " ", 123])
def test_invalid_name(invalid_name):
    with pytest.raises(WrongRouteError):
        TransportRoute(
            id="00000001",
            name=invalid_name,
            category="автобус",
            opening_year=2010,
            route_from="Москва",
            route_to="Химки",
            km=20.5
        )

@pytest.mark.parametrize("invalid_category", ["", "машина", 123])
def test_invalid_category(invalid_category):
    with pytest.raises(WrongRouteError):
        TransportRoute(
            id="00000001",
            name="Автобус №30",
            category=invalid_category,
            opening_year=2010,
            route_from="Москва",
            route_to="Химки",
            km=20.5
        )

@pytest.mark.parametrize("invalid_year", [0, -1, 2027, "2010", True])
def test_invalid_year(invalid_year):
    with pytest.raises(WrongRouteError):
        TransportRoute(
            id="00000001",
            name="Автобус №30",
            category="автобус",
            opening_year=invalid_year,
            route_from="Москва",
            route_to="Химки",
            km=20.5
        )

@pytest.mark.parametrize("invalid_route_from", ["", " ", 123])
def test_invalid_route_from(invalid_route_from):
    with pytest.raises(WrongRouteError):
        TransportRoute(
            id="00000001",
            name="Автобус №30",
            category="автобус",
            opening_year=2010,
            route_from=invalid_route_from,
            route_to="Химки",
            km=20.5
        )

@pytest.mark.parametrize("invalid_route_to", ["", " ", 123])
def test_invalid_route_to(invalid_route_to):
    with pytest.raises(WrongRouteError):
        TransportRoute(
            id="00000001",
            name="Автобус №30",
            category="автобус",
            opening_year=2010,
            route_from="Москва",
            route_to=invalid_route_to,
            km=20.5
        )

@pytest.mark.parametrize("invalid_km", [0, -10, "20.5", True])
def test_invalid_km(invalid_km):
    with pytest.raises(WrongRouteError):
        TransportRoute(
            id="00000001",
            name="Автобус №30",
            category="автобус",
            opening_year=2010,
            route_from="Москва",
            route_to="Химки",
            km=invalid_km
        )
