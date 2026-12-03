import pytest
from src.db.backend.memory import Database


# тест добавления
def test_add():
    db = Database()
    db.add("яблоко", 10, 50.0)
    assert len(db.get_all()) == 1
    assert db.get_all()[0].name == "яблоко"


# тест ошибки при добавлении
def test_add_error():
    db = Database()
    with pytest.raises(ValueError):
        db.add("груша", -5, 30.0)  # отрицательное количество


# тест поиска
def test_search():
    db = Database()
    db.add("яблоко", 10, 50.0)
    db.add("банан", 5, 20.0)
    result = db.search("ябл")
    assert len(result) == 1
    assert result[0].name == "яблоко"


# тест обновления
def test_update():
    db = Database()
    db.add("яблоко", 10, 50.0)
    db.update(1, new_price=60.0)  # меняем цену
    assert db.get_all()[0].price == 60.0


# тест ошибки при обновлении
def test_update_error():
    db = Database()
    with pytest.raises(ValueError):
        db.update(99, new_name="апельсин")  # товара с таким id нет


# тест удаления
def test_delete():
    db = Database()
    db.add("яблоко", 10, 50.0)
    db.delete(1)
    assert len(db.get_all()) == 0


# тест ошибки при удалении
def test_delete_error():
    db = Database()
    with pytest.raises(ValueError):
        db.delete(99)  # товара с таким id нет


# тест сортировки
def test_sort():
    db = Database()
    db.add("в", 1, 30.0)
    db.add("а", 2, 10.0)
    db.add("б", 3, 20.0)

    # сортируем по цене
    db.sort_products("price")
    assert db.get_all()[0].name == "а"
    assert db.get_all()[2].name == "в"