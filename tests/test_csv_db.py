import os
from src.db.backend.csv_db import CsvDatabase


def test_csv_save_and_load():
    # используем временный файл
    filename = "test_products.csv"

    # если файл остался с прошлого раза - удаляем
    if os.path.exists(filename):
        os.remove(filename)

    # создаем бд и добавляем товар
    db1 = CsvDatabase(filename)
    db1.add("морковка", 44, 16.0)

    # создаем новую бд (она должна загрузить данные из файла)
    db2 = CsvDatabase(filename)
    products = db2.get_all()

    assert len(products) == 1
    assert products[0].name == "морковка"
    assert products[0].count == 44

    # удаляем временный файл после теста
    if os.path.exists(filename):
        os.remove(filename)
