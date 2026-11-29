from dataclasses import dataclass

from .exceptions import WrongRouteError

AVAILABLE_CATEGORIES = {"метро", "поезд", "автобус", "трамвай", "паром", "самолет"}

@dataclass(frozen=True)
class TransportRoute:
    id: str
    name: str
    category: str
    opening_year: int
    route_from: str
    route_to: str
    km: float
 
    def __post_init__(self):
        if not isinstance(self.id, str) or self.id.strip() == '':
            raise WrongRouteError("Некорректный id")
        if not isinstance(self.name, str) or self.name.strip() == '':
            raise WrongRouteError("Некорректное имя")
        if type(self.km) not in (int, float) or self.km <= 0: 
            raise WrongRouteError("Расстояние должно быть положительным")
        if type(self.opening_year) is not int or self.opening_year <= 0 or self.opening_year > 2026:
            raise WrongRouteError("Некорректный год")
        if not isinstance(self.route_from, str) or self.route_from.strip() == '':
            raise WrongRouteError("Некорректное начало маршрута") 
        if not isinstance(self.route_to, str) or self.route_to.strip() == '':
            raise WrongRouteError("Некорректный конец маршрута")
        if not isinstance(self.category, str) or self.category not in AVAILABLE_CATEGORIES:
            raise WrongRouteError("Некорректная категория транспорта")