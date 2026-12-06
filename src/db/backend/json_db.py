import json
import os
from .memory import Database, Product

class JsonDatabase(Database):
    def __init__(self, filename="products.json"):
        super().__init__()
        self.filename = filename
        self._load()

    def _load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.products = [Product(p["id"], p["name"], p["count"], p["price"]) for p in data]
                    if self.products:
                        self.next_id = max(p.id for p in self.products) + 1
            except (json.JSONDecodeError, ValueError):
                self.products = []
                self.next_id = 1

    def _save(self):
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump([p.__dict__ for p in self.products], f, ensure_ascii=False, indent=4)
        except IOError as e:
            print(f"Ошибка сохранения: {e}")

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