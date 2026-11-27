import unittest
import math

from circle import area as circle_area, perimeter as circle_perimeter
from rectangle import area as rectangle_area, perimeter as rectangle_perimeter
from square import area as square_area, perimeter as square_perimeter
from triangle import area as triangle_area, perimeter as triangle_perimeter


class TestCircle(unittest.TestCase):
    
    def test_area_integer_radius(self):
        res = circle_area(2)
        self.assertAlmostEqual(res, math.pi * 4)

    def test_area_float_radius(self):
        res = circle_area(2.5)
        self.assertAlmostEqual(res, math.pi * 6.25)

    def test_area_zero_radius(self):
        res = circle_area(0)
        self.assertEqual(res, 0)

    def test_area_negative_radius(self):
        with self.assertRaises(ValueError):
            circle_area(-3)

    def test_area_string_radius_raises_type_error(self):
        with self.assertRaises(TypeError):
            circle_area("2")

    def test_perimeter_integer_radius(self):
        res = circle_perimeter(2)
        self.assertAlmostEqual(res, 2 * math.pi * 2)

    def test_perimeter_float_radius(self):
        res = circle_perimeter(1.5)
        self.assertAlmostEqual(res, 2 * math.pi * 1.5)

    def test_perimeter_zero_radius(self):
        res = circle_perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_negative_radius(self):
        with self.assertRaises(ValueError):
            circle_perimeter(-1)

    def test_perimeter_string_radius_raises_type_error(self):
        with self.assertRaises(TypeError):
            circle_perimeter("2")


class TestRectangle(unittest.TestCase):

    def test_area_integers(self):
        res = rectangle_area(3, 4)
        self.assertEqual(res, 12)

    def test_area_floats(self):
        res = rectangle_area(2.5, 4.0)
        self.assertAlmostEqual(res, 10.0)

    def test_area_zero_side(self):
        res = rectangle_area(0, 5)
        self.assertEqual(res, 0)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle_area(-3, 4)
            
    def test_area_negative_side2(self):
        with self.assertRaises(ValueError):
            rectangle_area(3, -4)
    
    def test_area_both_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle_area(-3, -4)

    def test_area_string_sides_raises_type_error(self):
        with self.assertRaises(TypeError):
            rectangle_area("3", 4)
        with self.assertRaises(TypeError):
            rectangle_area(3, "4")
        with self.assertRaises(TypeError):
            rectangle_area("3", "4")

    def test_perimeter_integers(self):
        res = rectangle_perimeter(3, 4)
        self.assertEqual(res, 14)

    def test_perimeter_floats(self):
        res = rectangle_perimeter(1.5, 2.5)
        self.assertAlmostEqual(res, 8.0)

    def test_perimeter_zero_sides(self):
        res = rectangle_perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_one_zero_side(self):
        res = rectangle_perimeter(5, 0)
        self.assertEqual(res, 10)

    def test_perimeter_square_case(self):
        self.assertEqual(rectangle_perimeter(5, 5), 20)

    def test_perimeter_negative_one_side(self):
        with self.assertRaises(ValueError):
            rectangle_perimeter(3, -4)
            
    def test_perimeter_negative_one_side2(self):
        with self.assertRaises(ValueError):
            rectangle_perimeter(-3, 4)

    def test_perimeter_both_sides_negative(self):
        with self.assertRaises(ValueError):
            rectangle_perimeter(-3, -4)

    def test_perimeter_string_sides_raises_type_error(self):
        with self.assertRaises(TypeError):
            rectangle_perimeter("3", 4)
        with self.assertRaises(TypeError):
            rectangle_perimeter(3, "4")
        with self.assertRaises(TypeError):
            rectangle_perimeter("3", "4")


class TestSquare(unittest.TestCase):

    def test_area_integer(self):
        res = square_area(4)
        self.assertEqual(res, 16)

    def test_area_float(self):
        res = square_area(2.5)
        self.assertAlmostEqual(res, 6.25)

    def test_area_zero(self):
        res = square_area(0)
        self.assertEqual(res, 0)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square_area(-3)

    def test_area_string_side_raises_type_error(self):
        with self.assertRaises(TypeError):
            square_area("4")

    def test_perimeter_integer(self):
        res = square_perimeter(4)
        self.assertEqual(res, 16)

    def test_perimeter_float(self):
        res = square_perimeter(1.5)
        self.assertAlmostEqual(res, 6.0)

    def test_perimeter_zero(self):
        res = square_perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square_perimeter(-3)

    def test_perimeter_string_side_raises_type_error(self):
        with self.assertRaises(TypeError):
            square_perimeter("4")


class TestTriangle(unittest.TestCase):

    def test_area_integers(self):
        res = triangle_area(6, 4)
        self.assertEqual(res, 12)

    def test_area_floats(self):
        res = triangle_area(3.0, 2.0)
        self.assertAlmostEqual(res, 3.0)

    def test_area_zero_base(self):
        res = triangle_area(0, 5)
        self.assertEqual(res, 0)

    def test_area_zero_height(self):
        res = triangle_area(5, 0)
        self.assertEqual(res, 0)

    def test_area_negative_base(self):
        with self.assertRaises(ValueError):
            triangle_area(-4, 2)

    def test_area_negative_height(self):
        with self.assertRaises(ValueError):
            triangle_area(4, -2)

    def test_area_both_negative(self):
        with self.assertRaises(ValueError):
            triangle_area(-4, -2)

    def test_area_string_args_raises_type_error(self):
        with self.assertRaises(TypeError):
            triangle_area("6", 4)
        with self.assertRaises(TypeError):
            triangle_area(6, "4")

    def test_perimeter_integers(self):
        res = triangle_perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_floats(self):
        res = triangle_perimeter(1.5, 2.5, 3.0)
        self.assertAlmostEqual(res, 7.0)

    def test_perimeter_zero_sides(self):
        res = triangle_perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_equilateral(self):
        res = triangle_perimeter(7, 7, 7)
        self.assertEqual(res, 21)

    def test_perimeter_negative_first_side(self):
        with self.assertRaises(ValueError):
            triangle_perimeter(-3, 4, 5)

    def test_perimeter_negative_second_side(self):
        with self.assertRaises(ValueError):
            triangle_perimeter(3, -4, 5)

    def test_perimeter_negative_third_side(self):
        with self.assertRaises(ValueError):
            triangle_perimeter(3, 4, -5)

    def test_perimeter_all_negative(self):
        with self.assertRaises(ValueError):
            triangle_perimeter(-3, -4, -5)

    def test_perimeter_string_sides_raises_type_error(self):
        with self.assertRaises(TypeError):
            triangle_perimeter("3", 4, 5)
        with self.assertRaises(TypeError):
            triangle_perimeter(3, "4", 5)
        with self.assertRaises(TypeError):
            triangle_perimeter(3, 4, "5")


class TestIntegration(unittest.TestCase):

    def test_square_vs_rectangle(self):
        a = 5
        self.assertEqual(square_area(a), rectangle_area(a, a))
        self.assertEqual(square_perimeter(a), rectangle_perimeter(a, a))

    def test_circle_consistency(self):
        r = 3
        self.assertAlmostEqual(
            circle_area(r) / circle_perimeter(r),
            r / 2
        )


if __name__ == "__main__":
    unittest.main()
