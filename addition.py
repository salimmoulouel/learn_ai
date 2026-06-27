def add_numbers(a, b):
    """
    Adds two numbers and returns their sum.

    This function takes two numerical inputs and returns their sum. It is designed to handle both integer and float inputs. The function will also work with negative numbers and zero.

    Parameters:
    a (int, float): The first number to be added.
    b (int, float): The second number to be added.

    Returns:
    int, float: The sum of the two numbers. The data type of the result will be float if either of the inputs is a float, or int if both inputs are integers.

    Examples:
    >>> add_numbers(3, 5)
    8

    >>> add_numbers(2.5, 3.5)
    6.0

    >>> add_numbers(-1, 5)
    4

    >>> add_numbers(0, 0)
    0

    Edge Cases:
    - If both inputs are zero, the result will be zero.
    - If one input is positive and the other is negative, the function will perform a subtraction and return the result accordingly.
    - The function does not check for invalid types like strings or None and assumes the inputs are valid numerical types.

    """
    return a + b


# Example usage:
# result = add_numbers(3, 5)
# print(result)  # Output: 8

import unittest


class TestAddNumbers(unittest.TestCase):
    def test_basic_functionality(self):
        # Test positive integers
        self.assertEqual(add_numbers(3, 5), 8)
        self.assertEqual(add_numbers(10, 10), 20)

        # Test with zero
        self.assertEqual(add_numbers(0, 0), 0)
        self.assertEqual(add_numbers(0, 5), 5)
        self.assertEqual(add_numbers(5, 0), 5)

        # Test negative numbers
        self.assertEqual(add_numbers(-3, -5), -8)
        self.assertEqual(add_numbers(-3, 5), 2)
        self.assertEqual(add_numbers(3, -5), -2)

    def test_float_inputs(self):
        # Test addition with floats
        self.assertEqual(add_numbers(2.5, 3.5), 6.0)
        self.assertEqual(add_numbers(-2.5, -3.5), -6.0)
        self.assertEqual(add_numbers(2.5, -3.5), -1.0)

    def test_mixed_type_inputs(self):
        # Test with mixture of int and float
        self.assertEqual(add_numbers(5, 2.5), 7.5)
        self.assertEqual(add_numbers(-2, 2.5), 0.5)
        self.assertEqual(add_numbers(2.5, 2), 4.5)

    def test_edge_cases(self):
        # Test adding very large and very small numbers
        self.assertEqual(add_numbers(1e100, 1e100), 2e100)
        self.assertEqual(add_numbers(-1e100, 1e100), 0)
        self.assertEqual(add_numbers(1e-100, 1e-100), 2e-100)

    def test_error_cases(self):
        # Test with incorrect types, expecting the function to raise an error
        with self.assertRaises(TypeError):
            add_numbers("a", 5)
        with self.assertRaises(TypeError):
            add_numbers(None, 5)
        with self.assertRaises(TypeError):
            add_numbers([1, 2], (3, 4))


# Run the tests
unittest.main(argv=[""], verbosity=2, exit=False)
