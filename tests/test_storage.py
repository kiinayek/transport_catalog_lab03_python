import json

import pytest

from transport_catalog.catalog import RouteCatalog
from transport_catalog.exceptions import (
    CorruptedFileError,
    UnsupportedFormatVersionError,
)


def test_round_trip(filled_catalog, tmp_path):
    path = tmp_path / "test.json"
    filled_catalog.save(path)
    new_catalog = RouteCatalog()
    new_catalog.load(path)
    assert len(filled_catalog) == len(new_catalog)
    assert [i for i in filled_catalog] == [i for i in new_catalog]

def test_corrupted_json(catalog, tmp_path):
    path = tmp_path / "test.json"
    path.write_text('{"format_version": 1')
    with pytest.raises(CorruptedFileError):
        catalog.load(path)

def test_unsupported_version(catalog, tmp_path):
    path = tmp_path / "test.json"
    path.write_text('{"format_version": 999, "items": []}')
    with pytest.raises(UnsupportedFormatVersionError):
        catalog.load(path)

def test_atomic_load(filled_catalog, tmp_path):
    path = tmp_path / "test.json"
    old_items = list(filled_catalog)
    routes = {
        "format_version": 1,
        "items": [
            {
                "id": "00000004",
                "name": "Автобус №23",
                "category": "автобус",
                "opening_year": 2008,
                "route_from": "Москва",
                "route_to": "Красногорск",
                "km": 23
            },
            {
                "id": "00000005",
                "name": "Трамвай №10",
                "category": "трамвай",
                "opening_year": 2015,
                "route_from": "Москва",
                "route_to": "Химки",
                "km": -15
            }
        ]
    }

    path.write_text(json.dumps(routes), encoding="utf-8")

    with pytest.raises(CorruptedFileError):
        filled_catalog.load(path)

    assert list(filled_catalog) == old_items
