
import pytest
from scripts.chp2.video3.mapmaker_exceptions_start import Point


def test_make_one_point():
    p1 = Point("Dakar", 14.7167, 17.4677)
    assert p1.get_lat_long() == (14.7167, 17.4677)


# pytest context manager, raise an exception
def test_invalid_point_generation():
    with pytest.raises(ValueError) as exp:
        Point("lima", 12.11386, -555.0894)
    assert str(exp.value) == "Invalid latitude or longitude"


def test_invalid_city_name():
    with pytest.raises(TypeError) as exp:
        Point(123, 14.7167, 17.4677)
    assert str(exp.value) == "Invalid type of data for city name"
