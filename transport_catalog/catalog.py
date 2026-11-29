import json
from dataclasses import asdict

from .exceptions import (
    CorruptedFileError,
    DuplicateIdError,
    ObjectNotFoundError,
    UnsupportedFormatVersionError,
    WrongRouteError,
)
from .models import TransportRoute


class RouteCatalog:
    def __init__(self):
        self.items = {}
        self.category_index = {}

    def add(self, item):
        if not isinstance(item, TransportRoute):
            raise WrongRouteError("Некорректный маршрут")
        elif item.id in self.items:
            raise DuplicateIdError("Маршрут с таким id уже существует")
        self.items[item.id] = item
        if item.category not in self.category_index:
            self.category_index[item.category] = set()
        self.category_index[item.category].add(item.id)

    def get(self, item_id):
        if item_id not in self.items:
            raise ObjectNotFoundError("Маршрут с таким id не найден")
        return self.items[item_id]

    def remove(self, item_id):
        if item_id not in self.items:
            raise ObjectNotFoundError("Маршрут с таким id не найден")
        
        category = self.items[item_id].category
        self.category_index[category].remove(item_id)
        if len(self.category_index[category]) == 0:
            del self.category_index[category]

        del self.items[item_id]

    def find_by_category(self, category):
        ids = self.category_index.get(category, set())
        res = []
        for i in ids:
            res.append(self.items[i])
        return res
    
    def find_by_name(self, name):
        res = []
        for route in self.items.values():
            if name.lower() in route.name.lower():
                res.append(route)
        return res 

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        yield from self.items.values()

    def __contains__(self, item_id):
        return item_id in self.items

    def save(self, path="report.json"):
        routes = []
        for route_id in self.items:
            routes.append(asdict(self.items[route_id]))
        res = {"format_version": 1, "items": routes}

        with open(path, "w", encoding="utf-8") as file:
            json.dump(res, file, ensure_ascii=False, indent=4)

    def load(self, path="report.json"):
        try:
            with open(path, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise CorruptedFileError("Корневой элемент JSON должен быть словарем")

            if "format_version" not in data or type(data["format_version"]) is not int:
                raise CorruptedFileError("Некорректное поле format_version")

            if data["format_version"] != 1:
                raise UnsupportedFormatVersionError("Неподдерживаемая версия формата")

            if "items" not in data or not isinstance(data["items"], list):
                raise CorruptedFileError("Поле items должно быть списком")

            temp = RouteCatalog()
            for route in data["items"]:
                temp_route = TransportRoute(**route)
                temp.add(temp_route)

        except (
            json.JSONDecodeError,  # Нарушение синтаксиса JSON
            UnicodeDecodeError,    # Некорректная кодировка файла
            KeyError,              # Отсутствие обязательного ключа словаря
            TypeError,             # Неправильный тип данных или аргументы конструктора
            WrongRouteError,       # Нарушение инвариантов маршрута
            DuplicateIdError       # Повтор ID маршрута
        ) as e:
            raise CorruptedFileError("Некорректное содержимое файла") from e

        self.items = temp.items
        self.category_index = temp.category_index
