import unittest

from scripts.cs5001.car import Car

class CrashTest(unittest.TestCase):
    def test_init(self):
        car1 = Car("toyota", "corolla", 2020, 20000)
        
        self.assertEqual(car1.make, "toyota")
        self.assertEqual(car1.model, "corolla")
        self.assertEqual(car1.year, 2020)
        self.assertEqual(car1.price, 20000)
        