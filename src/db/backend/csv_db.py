import csv
import os
from .memory import Database, Product

class CsvDatabase(Database):
    def __init__(self, filename="products.csv"):
        super().__init__()
        self.filename = filename
        self._load()

    def _load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8", newline="") as f:
                    reader = csv.DictReader(f)
                    self.products = []
                    for row in reader:
                        p = Product(int(row["id"]), row["name"], int(row["count"]), float(row["price"]))
                        self.products.append(p)
                    if self.products:
                        self.next_id = max(p.id for p in self.products) + 1
            except Exception:
                self.products = []
                self.next_id = 1

    def _save(self):
        try:
            with open(self.filename, "w", encoding="utf-8", newline="") as f:
                fieldnames = ["id", "name", "count", "price"]
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                for p in self.products:
                    writer.writerow({"id": p.id, "name": p.name, "count": p.count, "price": p.price})
        except Exception as e:
            print(f"Ошибка сохранения в CSV: {e}")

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