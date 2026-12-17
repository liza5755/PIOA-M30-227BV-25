import json
import os
from .memory import Database, Product


class JsonDatabase(Database):
    def __init__(self, filename="products.json"):
        super().__init__()
        self.filename = filename
        self._load()

    def _load(self):
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, list):
                raise ValueError("корневой элемент JSON должен быть списком")

            loaded_products = []
            for item in data:
                if not isinstance(item, dict):
                    raise ValueError("запись в файле должна быть объектом")
                if not {"id", "name", "count", "price"}.issubset(item.keys()):
                    raise ValueError("в записи отсутствуют обязательные поля")

                product_id = int(item["id"])
                name = str(item["name"]).strip()
                count = int(item["count"])
                price = float(item["price"])

                if product_id <= 0 or count < 0 or price < 0:
                    raise ValueError("некорректные значения полей записи")

                loaded_products.append(Product(product_id, name, count, price))

            self.products = loaded_products
            if self.products:
                self.next_id = max(p.id for p in self.products) + 1
            else:
                self.next_id = 1

        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
            print(f"Ошибка загрузки из {self.filename}: {e}. База пуста.")
            self.products = []
            self.next_id = 1

    def _save(self):
        try:
            data = []
            for p in self.products:
                if not isinstance(p, Product):
                    raise TypeError("в списке найден объект неверного типа")
                data.append({
                    "id": int(p.id),
                    "name": str(p.name),
                    "count": int(p.count),
                    "price": float(p.price),
                })

            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)

        except (OSError, TypeError, ValueError) as e:
            print(f"Ошибка сохранения в {self.filename}: {e}")

    def add(self, name, count, price):
        res = super().add(name, count, price)
        self._save()
        return res

    def update(self, product_id, new_name=None, new_count=None, new_price=None):
        res = super().update(product_id, new_name, new_count, new_price)
        self._save()
        return res

    def delete(self, product_id):
        super().delete(product_id)
        self._save()

    def sort_products(self, field, reverse=False):
        super().sort_products(field, reverse)
        self._save()