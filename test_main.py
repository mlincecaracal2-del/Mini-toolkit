import unittest

from main import calculate, convert_length, convert_temperature


class LengthConversionTests(unittest.TestCase):
    def test_millimeters_to_inches(self):
        self.assertAlmostEqual(convert_length(25.4, "mm", "in"), 1.0)

    def test_meters_to_centimeters(self):
        self.assertAlmostEqual(convert_length(2, "m", "cm"), 200)

    def test_invalid_unit(self):
        with self.assertRaises(ValueError):
            convert_length(1, "mile", "m")


class TemperatureConversionTests(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(convert_temperature(0, "C", "F"), 32)

    def test_kelvin_to_celsius(self):
        self.assertAlmostEqual(convert_temperature(273.15, "K", "C"), 0)

    def test_below_absolute_zero(self):
        with self.assertRaises(ValueError):
            convert_temperature(-300, "C", "K")


class CalculatorTests(unittest.TestCase):
    def test_operations(self):
        self.assertEqual(calculate(8, "+", 2), 10)
        self.assertEqual(calculate(8, "-", 2), 6)
        self.assertEqual(calculate(8, "*", 2), 16)
        self.assertEqual(calculate(8, "/", 2), 4)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(8, "/", 0)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(8, "^", 2)


if __name__ == "__main__":
    unittest.main()
