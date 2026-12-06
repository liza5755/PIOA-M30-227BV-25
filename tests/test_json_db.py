import os

from src.db.backend.json_db import JsonDatabase


def test_json_save_and_load():
    # используем временный файл для теста
    filename = "test_products.json"

    # если файл остался с прошлого раза - удаляем
    if os.path.exists(filename):
        os.remove(filename)

    # создаем бд и добавляем товар
    db1 = JsonDatabase(filename)
    db1.add("яблоко", 10, 50.0)

    # создаем новую бд (она должна загрузить данные из файла)
    db2 = JsonDatabase(filename)
    products = db2.get_all()

    assert len(products) == 1
    assert products[0].name == "яблоко"

    # удаляем временный файл после теста
    if os.path.exists(filename):
        os.remove(filename)