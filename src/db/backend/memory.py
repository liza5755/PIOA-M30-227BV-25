# класс товара
class Product:
    def __init__(self, product_id, name, count, price):
        self.id = product_id
        self.name = name
        self.count = count
        self.price = price


# класс базы данных
class Database:
    def __init__(self):
        # список для товаров
        self.products = []
        self.next_id = 1

    # добавление
    def add(self, name, count, price):
        if count < 0 or price < 0:
            raise ValueError("число не может быть меньше нуля")

        new_product = Product(self.next_id, name, count, price)
        self.products.append(new_product)
        self.next_id += 1
        return new_product

    # показать все
    def get_all(self):
        return self.products

    # поиск
    def search(self, name_part="", max_price=None):
        result = []
        for p in self.products:
            if name_part.lower() in p.name.lower() and (max_price is None or p.price <= max_price):
                result.append(p)
        return result

    # обновление
    def update(self, product_id, new_name=None, new_count=None, new_price=None):

        if new_count is not None and new_count < 0:
            raise ValueError("число не может быть меньше нуля")
        if new_price is not None and new_price < 0:
            raise ValueError("число не может быть меньше нуля")

        for p in self.products:
            if p.id == product_id:
                if new_name is not None:
                    p.name = new_name
                if new_count is not None:
                    p.count = new_count
                if new_price is not None:
                    p.price = new_price
                return p
        raise ValueError("товар с таким ID не найден")

    # удаление
    def delete(self, product_id):
        for p in self.products:
            if p.id == product_id:
                self.products.remove(p)
                return
        raise ValueError("товар с таким ID не найден")

    # сортировка
    def sort_products(self, field, reverse=False):
        if field not in ["name", "count", "price"]:
            raise ValueError("неверное поле для сортировки")

        self.products.sort(key=lambda p: getattr(p, field), reverse=reverse)