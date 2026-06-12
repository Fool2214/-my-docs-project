from logic import *
import pytest

def test_adding():
    warehouse = Warehouse()


    assert warehouse.add_item("cake", "food", 12) == 1


    with pytest.raises(ValueError):
        warehouse.add_item("cake", "food", -12)
    with pytest.raises(ValueError):
        warehouse.add_item("cake", "", 12)
    with pytest.raises(ValueError):
        warehouse.add_item("", "food", 12)

def test_updating():
    warehouse = Warehouse()
    warehouse.add_item("cake", "food", 12)


    assert warehouse.update_stock(1, 1) == 13


    with pytest.raises(KeyError):
        warehouse.update_stock(213123, 1)
    with pytest.raises(ValueError):
        warehouse.update_stock(1, -3)

def test_low():
    warehouse = Warehouse()
    warehouse.add_item("cake", "food", 12)
    warehouse.add_item("bread", "food", 0)
    warehouse.add_item("pizza", "food", 0)
    warehouse.add_item("donut", "food", 0)


    assert warehouse.get_low_stock(1) == [
        {'name': 'bread', 'category': 'food', 'stock': 0},
        {'name': 'pizza', 'category': 'food', 'stock': 0},
        {'name': 'donut', 'category': 'food', 'stock': 0}
    ]


    with pytest.raises(ValueError):
        warehouse.get_low_stock(-12)

def test_delete():
    warehouse = Warehouse()
    warehouse.add_item("cake", "food", 12)
    warehouse.add_item("bread", "food", 0)
    warehouse.add_item("pizza", "food", 0)

    # Успешное удаление
    assert warehouse.delete_item(2) is True



    with pytest.raises(KeyError):
        warehouse.delete_item(4)
