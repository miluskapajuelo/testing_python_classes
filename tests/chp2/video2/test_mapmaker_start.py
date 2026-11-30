

from scripts.chp2.video2.mapmaker_start import Point


def test_make_one_point():
    p1 = Point('Dakar', 14.7167, 17.46788)
    assert p1.get_last_long() == (14.7167, 17.46788)
