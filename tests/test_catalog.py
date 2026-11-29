import pytest

from transport_catalog.exceptions import DuplicateIdError, ObjectNotFoundError


def test_add(catalog, route):
    catalog.add(route)
    assert len(catalog) == 1
    assert route.id in catalog

def test_get(catalog, route):
    catalog.add(route)
    assert catalog.get(route.id) == route

def test_remove(catalog, route):
    catalog.add(route)
    catalog.remove(route.id)
    assert len(catalog) == 0
    assert route.id not in catalog

def test_duplicate_id(catalog, route):
    catalog.add(route)
    with pytest.raises(DuplicateIdError):
        catalog.add(route)
    assert len(catalog) == 1

def test_get_not_found(catalog, route):
    with pytest.raises(ObjectNotFoundError):
        catalog.get(route.id)

def test_remove_not_found(catalog, route):
    with pytest.raises(ObjectNotFoundError):
        catalog.remove(route.id)

def test_find_by_category(filled_catalog):
    res = filled_catalog.find_by_category("автобус")
    res1 = filled_catalog.find_by_category("самолет")
    assert len(res) == 2
    assert {r.id for r in res} == {"00000001", "00000002"}
    assert {r.category for r in res} == {"автобус"}
    assert res1 == []

def test_find_by_name(filled_catalog):
    res1 = filled_catalog.find_by_name("АВТОБУС")
    res2 = filled_catalog.find_by_name("№23")
    res3 = filled_catalog.find_by_name("поезд")
    assert len(res1) == 2
    assert {r.id for r in res1} == {"00000001", "00000002"}
    assert len(res2) == 1
    assert res2[0].id == "00000002"
    assert len(res3) == 0

def test_search_independence(filled_catalog):
    buses = filled_catalog.find_by_category("автобус")
    buses.clear()
    assert len(filled_catalog) == 3
    assert len(filled_catalog.find_by_category("автобус")) == 2

    buses = filled_catalog.find_by_name("автобус")
    buses.clear()
    assert len(filled_catalog) == 3
    assert len(filled_catalog.find_by_name("автобус")) == 2

def test_iteration_order(filled_catalog):
    ids = [r.id for r in filled_catalog]
    ids2 = [r.id for r in filled_catalog]
    assert ids == ["00000001", "00000002", "00000003"]
    assert ids == ids2

def test_category_index(filled_catalog):
    assert filled_catalog.category_index == {
        "автобус": {"00000001", "00000002"},
        "трамвай": {"00000003"}
    }

def test_category_index_remove(filled_catalog):
    filled_catalog.remove("00000001")
    assert filled_catalog.category_index["автобус"] == {"00000002"}

    filled_catalog.remove("00000002")
    assert "автобус" not in filled_catalog.category_index
    assert filled_catalog.find_by_category("автобус") == []