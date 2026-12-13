import unittest
from rectangle import area, perimeter

class RectangleTestCase(unittest.TestCase):
    def test_normal_area(self):
        self.assertEqual(area(5, 4), 20)

    def test_zero_area(self):
        self.assertEqual(area(0, 0), 0)
    
    def test_area_notequal(self):
        self.assertNotEqual(area(5, 4), 16)

    def test_normal_perimeter(self):
        self.assertEqual(perimeter(5, 4), 18)
    
    def test_zero_perimeter(self):
        self.assertEqual(perimeter(0, 0), 0)
    
    def test_perimeter_notequal(self):
        self.assertNotEqual(perimeter(9, 10), 123)