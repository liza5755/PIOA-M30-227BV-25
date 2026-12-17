import csv
import os
from .memory import Database, Product


class CsvDatabase(Database):
    def __init__(self, filename="products.csv"):
        super().__init__()
        self.filename = filename
        self._load()

    def _load(self):
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r", encoding="utf-8", newline="") as f:
                reader = csv.DictReader(f)

                required_fields = {"id", "name", "count", "price"}
                if reader.fieldnames is None or not required_fields.issubset(set(reader.fieldnames)):
                    raise ValueError("в CSV-файле отсутствуют обязательные столбцы")

                loaded_products = []
                for row in reader:
                    if row is None:
                        raise ValueError("пустая строка в CSV-файле")

                    product_id = int(row["id"])
                    name = str(row["name"]).strip()
                    count = int(row["count"])
                    price = float(row["price"])

                    if product_id <= 0 or count < 0 or price < 0:
                        raise ValueError("некорректные значения полей записи")

                    loaded_products.append(Product(product_id, name, count, price))

                self.products = loaded_products
                if self.products:
                    self.next_id = max(p.id for p in self.products) + 1
                else:
                    self.next_id = 1

        except (OSError, csv.Error, KeyError, TypeError, ValueError, UnicodeError) as e:
            print(f"Ошибка загрузки из {self.filename}: {e}. База пустая.")
            self.products = []
            self.next_id = 1

    def _save(self):
        try:
            rows = []
            for p in self.products:
                if not isinstance(p, Product):
                    raise TypeError("в списке найден объект неверного типа")

                # Защита от суррогатных символов, которые иногда возникают при вводе
                clean_name = str(p.name).encode("utf-8", "replace").decode("utf-8")

                rows.append({
                    "id": int(p.id),
                    "name": clean_name,
                    "count": int(p.count),
                    "price": float(p.price),
                })

            with open(self.filename, "w", encoding="utf-8", newline="") as f:
                fieldnames = ["id", "name", "count", "price"]
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows)

        except (OSError, csv.Error, TypeError, ValueError, UnicodeError) as e:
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