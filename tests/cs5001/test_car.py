import pytest
from scripts.cs5001.car import Car

# Atributtes
# happy path


def test_car_happy_path():
    car1 = Car("toyota", "corolla", 2020, 20000)

    assert car1.make == "toyota"
    assert car1.model == "corolla"
    assert car1.year == 2020
    assert car1.price == 20000


# sad path, raise errors
def test_car_price():
    with pytest.raises(ValueError) as exp:
        Car("toyota", "corolla", 2020, -2)

    assert str(exp.value) == "price can not be a neg number"


def test_car_type_make_and_model():
    with pytest.raises(TypeError) as exp:
        Car(1, 3, 2020, 2000)

    assert str(exp.value) == "make or model is not string"


def test_car_year():
    with pytest.raises(ValueError) as exp:
        Car("toyota", "corolla", 1200, 30000)
    assert str(exp.value) == "year should be greater than 1996"


# Methods
def test_add_feature():
    item = "leather seats"
    car1 = Car("toyota", "corolla", 2020, 20000)

    with pytest.raises(Exception) as exp:
        car1.add_feature(item)

    assert str(exp.value) == "unknown item"


def test_add_feature_heated_seats():
    item = "heated seats"
    car1 = Car("toyota", "corolla", 2020, 20000)
    initial_price = car1.price
    car1.add_feature(item)
    assert car1.price == initial_price + 200


# Methods
def test_add_feature_power_steering():
    item = "power steering"
    car1 = Car("toyota", "corolla", 2020, 20000)
    initial_price = car1.price
    car1.add_feature(item)
    assert car1.price == initial_price + 35
