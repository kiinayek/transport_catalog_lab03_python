from transport_catalog.catalog import RouteCatalog
from transport_catalog.exceptions import CatalogError
from transport_catalog.models import TransportRoute

DEMO_ROUTES = [
    TransportRoute(
        "00000001", "Автобус №30", "автобус",
        2010, "Москва", "Химки", 20.5
    ),
    TransportRoute(
        "00000002", "Автобус №23", "автобус",
        2008, "Москва", "Красногорск", 23
    ),
    TransportRoute(
        "00000003", "Трамвай №6", "трамвай",
        2011, "Москва", "Люберцы", 24
    ),
    TransportRoute(
        "00000004", "Замоскворецкая линия", "метро",
        1964, "Войковская", "Сокол", 1.9
    ),
    TransportRoute(
        "00000005", "Сапсан", "поезд",
        2009, "Москва", "Санкт-Петербург", 650
    ),
    TransportRoute(
        "00000006", "Рейс SU100", "самолет",
        2015, "Москва", "Калининград", 1100
    ),
    TransportRoute(
        "00000007", "Паром №1", "паром",
        2012, "Владивосток", "Попова", 25
    ),
    TransportRoute(
        "00000008", "Трамвай №27", "трамвай",
        2005, "ВДНХ", "Медведково", 12
    )
]

def print_menu():
    print("\n===== КАТАЛОГ ТРАНСПОРТНЫХ МАРШРУТОВ =====")
    print("1. Добавить готовый маршрут")
    print("2. Найти маршрут по ID")
    print("3. Удалить маршрут")
    print("4. Поиск по категории")
    print("5. Поиск по названию")
    print("6. Вывести все маршруты")
    print("7. Количество маршрутов")
    print("8. Сохранить каталог")
    print("9. Загрузить каталог")
    print("10. Добавить маршрут вручную")
    print("11. Добавить все готовые маршруты")
    print("0. Выход")

def print_route(route):
    print(f"ID: {route.id}")
    print(f"Название: {route.name}")
    print(f"Категория: {route.category}")
    print(f"Год открытия: {route.opening_year}")
    print(f"Маршрут: {route.route_from} — {route.route_to}")
    print(f"Расстояние: {route.km} км")
    print(" ")

def print_routes(routes):
    if not routes:
        print("Маршруты не найдены")
        return
    for route in routes:
        print_route(route)

def input_route(catalog):
    route_id = input("ID (Enter — автоматическая генерация): ").strip()
    if not route_id:
        i = 1
        while f"{i:08d}" in catalog:
            i += 1
        route_id = f"{i:08d}"

    name = input("Название: ").strip()

    print("Категории: метро, поезд, автобус, трамвай, паром, самолет")

    category = input("Категория: ").strip().lower()
    opening_year = int(input("Год открытия: "))
    route_from = input("Начальная точка: ").strip()
    route_to = input("Конечная точка: ").strip()
    km = float(input("Расстояние в км: "))

    return TransportRoute(
        id=route_id,
        name=name,
        category=category,
        opening_year=opening_year,
        route_from=route_from,
        route_to=route_to,
        km=km,
    )

def add_demo_route(catalog):
    print("\nДоступные маршруты:")

    for i, route in enumerate(DEMO_ROUTES, start=1):
        print(f"{i}. {route.name} (ID: {route.id})")

    number = int(input("Выберите маршрут: "))

    if not 1 <= number <= len(DEMO_ROUTES):
        print("Некорректный номер маршрута")
        return

    catalog.add(DEMO_ROUTES[number - 1])
    print("Маршрут успешно добавлен")

def main():
    catalog = RouteCatalog()

    while True:
        print_menu()
        command = input("Выберите действие: ").strip()

        try:
            match command:
                case "1":
                    add_demo_route(catalog)

                case "2":
                    route_id = input("Введите ID: ").strip()
                    print_route(catalog.get(route_id))

                case "3":
                    route_id = input("Введите ID: ").strip()
                    catalog.remove(route_id)
                    print("Маршрут удалён")

                case "4":
                    category = input("Введите категорию: ").strip().lower()
                    print_routes(catalog.find_by_category(category))

                case "5":
                    name = input("Введите название: ").strip()
                    print_routes(catalog.find_by_name(name))

                case "6":
                    print_routes(list(catalog))

                case "7":
                    print(f"Количество маршрутов: {len(catalog)}")

                case "8":
                    path = input("Путь к файлу (Enter — report.json): ").strip()
                    catalog.save(path or "report.json")
                    print("Каталог сохранён")

                case "9":
                    path = input("Путь к файлу (Enter — report.json): ").strip()
                    catalog.load(path or "report.json")
                    print("Каталог загружен")

                case "10":
                    route = input_route(catalog)
                    catalog.add(route)
                    print(f"Маршрут успешно добавлен. ID: {route.id}")

                case "11":
                    count = 0
                    for route in DEMO_ROUTES:
                        if route.id not in catalog:
                            catalog.add(route)
                            count += 1
                    print(f"Добавлено маршрутов: {count}")

                case "0":
                    break

                case _:
                    print("Неизвестная команда")

        except (CatalogError, ValueError, OSError) as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
