from .backend.json_db import JsonDatabase
from .backend.csv_db import CsvDatabase
from .backend.memory import Database

def start():
    print("Какую базу данных использовать?")
    print("1. JSON")
    print("2. CSV")
    print("3. In-memory")
    db_choice = input("Твой выбор (1/2/3): ")

    if db_choice == "2":
        db = CsvDatabase()
    elif db_choice == "3":
        db = Database()
    else:
        db = JsonDatabase()

    while True:
        print("\n--- меню ---")
        print("1. добавить товар")
        print("2. показать все")
        print("3. поиск")
        print("4. обновить")
        print("5. удалить")
        print("6. сортировка")
        print("0. выход")

        choice = input("выбери пункт: ")

        try:
            if choice == "1":
                name = input("название: ")
                count = int(input("количество: "))
                price = float(input("цена: "))
                db.add(name, count, price)
                print("товар добавлен")

            elif choice == "2":
                products = db.get_all()
                if not products:
                    print("база пуста")
                for p in products:
                    print(f"ID: {p.id} | {p.name} | {p.count} шт | {p.price} руб")

            elif choice == "3":
                name = input("часть названия: ")
                max_p = input("макс цена (нажми Enter если без ограничений): ")
                if max_p == "":
                    max_p = None
                else:
                    max_p = float(max_p)

                products = db.search(name, max_p)
                if not products:
                    print("ничего не найдено")
                for p in products:
                    print(f"ID: {p.id} | {p.name} | {p.count} шт | {p.price} руб")

            elif choice == "4":
                pid = int(input("введи ID товара: "))
                name = input("новое название (Enter - пропустить): ")
                count = input("новое количество (Enter - пропустить): ")
                price = input("новая цена (Enter - пропустить): ")

                # если пусто, отправляем None
                name = name if name != "" else None
                count = int(count) if count != "" else None
                price = float(price) if price != "" else None

                db.update(pid, name, count, price)
                print("товар обновлен")

            elif choice == "5":
                pid = int(input("введи ID для удаления: "))
                db.delete(pid)
                print("товар удален")

            elif choice == "6":
                field = input("сортировать по (name/count/price): ")
                direction = input("по возрастанию (1) или убыванию (2)?: ")
                reverse = True if direction == "2" else False

                db.sort_products(field, reverse)
                print("отсортировано. выбери пункт 2, чтобы посмотреть результат")

            elif choice == "0":
                print("выход...")
                break
            else:
                print("нет такого пункта")

        except ValueError as e:
            print(f"ошибка ввода: {e}")