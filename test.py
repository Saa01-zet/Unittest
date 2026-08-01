import unittest
from set_element import NumberSet
from number_conversion import NumberConverter

class TestNumberSet(unittest.TestCase):

    def setUp(self):
        self.numbers = [5, 10, 15, 20, 25]
        self.number_set = NumberSet(self.numbers)

    def test_initialization(self):
        self.assertEqual(self.number_set.numbers, [5, 10, 15, 20, 25])

        with self.assertRaises(ValueError):
            NumberSet([])

    def test_sum(self):
        self.assertEqual(self.number_set.sum(), 75)

        test_set = NumberSet([1, 2, 3, 4])
        self.assertEqual(test_set.sum(), 10)

    def test_average(self):
        self.assertEqual(self.number_set.average(), 15.0)

        test_set = NumberSet([1, 2, 3, 4])
        self.assertEqual(test_set.average(), 2.5)

    def test_maximum(self):
        self.assertEqual(self.number_set.maximum(), 25)

        test_set = NumberSet([-5, 0, 10, -20])
        self.assertEqual(test_set.maximum(), 10)

    def test_minimum(self):
        self.assertEqual(self.number_set.minimum(), 5)

        test_set = NumberSet([-5, 0, 10, -20])
        self.assertEqual(test_set.minimum(), -20)

    def test_add_number(self):
        self.number_set.add_number(30)
        self.assertEqual(self.number_set.numbers, [5, 10, 15, 20, 25, 30])
        self.assertEqual(self.number_set.sum(), 105)

    def test_remove_number(self):
        self.number_set.remove_number(15)
        self.assertEqual(self.number_set.numbers, [5, 10, 20, 25])

        with self.assertRaises(ValueError):
            self.number_set.remove_number(100)

    def test_string_representation(self):
        self.assertEqual(str(self.number_set), "NumberSet([5, 10, 15, 20, 25])")


class TestNumberConverter(unittest.TestCase):

    def setUp(self):
        self.converter = NumberConverter(255)

    def test_initialization(self):
        self.assertEqual(self.converter.value, 255)

        default_converter = NumberConverter()
        self.assertEqual(default_converter.value, 0)

    def test_value_property(self):
        self.assertEqual(self.converter.value, 255)

        self.converter.value = 100
        self.assertEqual(self.converter.value, 100)

        with self.assertRaises(TypeError):
            self.converter.value = "не число"

    def test_to_binary(self):
        self.assertEqual(self.converter.to_binary(), "11111111")

        self.converter.value = 10
        self.assertEqual(self.converter.to_binary(), "1010")

        self.converter.value = 0
        self.assertEqual(self.converter.to_binary(), "0")

        self.converter.value = 5.5
        self.assertEqual(self.converter.to_binary(), "101.1")

    def test_to_octal(self):
        self.assertEqual(self.converter.to_octal(), "377")

        self.converter.value = 10
        self.assertEqual(self.converter.to_octal(), "12")

        self.converter.value = 0
        self.assertEqual(self.converter.to_octal(), "0")

        self.converter.value = 8.5
        self.assertEqual(self.converter.to_octal(), "10.4")

    def test_to_hexadecimal(self):
        self.assertEqual(self.converter.to_hexadecimal(), "FF")

        self.converter.value = 16
        self.assertEqual(self.converter.to_hexadecimal(), "10")

        self.converter.value = 0
        self.assertEqual(self.converter.to_hexadecimal(), "0")

        self.converter.value = 15.5
        self.assertEqual(self.converter.to_hexadecimal(), "F.8")

    def test_multiple_conversions(self):
        self.converter.value = 42
        self.assertEqual(self.converter.to_binary(), "101010")
        self.assertEqual(self.converter.to_octal(), "52")
        self.assertEqual(self.converter.to_hexadecimal(), "2A")

    def test_negative_numbers(self):
        self.converter.value = -10
        self.assertEqual(self.converter.to_binary(), "-1010")
        self.assertEqual(self.converter.to_octal(), "-12")
        self.assertEqual(self.converter.to_hexadecimal(), "-A")

    def test_string_representation(self):
        self.assertEqual(str(self.converter), "NumberConverter(value=255)")
        self.converter.value = 100
        self.assertEqual(str(self.converter), "NumberConverter(value=100)")

if __name__ == '__main__':
    unittest.main()