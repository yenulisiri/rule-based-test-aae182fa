import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.0, 4.0)
        self.assertEqual(result, 6.0)
        self.assertEqual(self.calculator.getResult(), 6.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5.0, -3.0)
        self.assertEqual(result, -8.0)
        self.assertEqual(self.calculator.getResult(), -8.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-10.0, -4.0)
        self.assertEqual(result, -6.0)
        self.assertEqual(self.calculator.getResult(), -6.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-2.5, 4.0)
        self.assertEqual(result, -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Division by zero is not allowed.")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear_result(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_large_numbers(self):
        result = self.calculator.add(1e10, 1e10)
        self.assertEqual(result, 2e10)

    def test_subtract_large_numbers(self):
        result = self.calculator.subtract(1e10, 1e10)
        self.assertEqual(result, 0.0)

    def test_multiply_large_numbers(self):
        result = self.calculator.multiply(1e5, 1e5)
        self.assertEqual(result, 1e10)

    def test_divide_large_numbers(self):
        result = self.calculator.divide(1e10, 1e5)
        self.assertEqual(result, 1e5)

    def test_add_zero(self):
        result = self.calculator.add(5, 0)
        self.assertEqual(result, 5)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5, 0)
        self.assertEqual(result, 5)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_with_zero_numerator(self):
        result = self.calculator.divide(0, 5)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_operation_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("5.0 + 3.0 = 8.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '10', '4', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtract_operation_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.0 - 4.0 = 6.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '2.5', '4', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiply_operation_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("2.5 * 4.0 = 10.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_operation_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.0 / 2.0 = 5.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Calculator cleared.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_exit_operation_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Goodbye!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_input_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid input. Please enter a valid number.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_by_zero_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Error: Division by zero is not allowed.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_choice_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice. Please try again.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '5', '3', '2', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiple_operations_ui(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("10.0 - 2.0 = 8.0", output)

    @patch('builtins.input', side_effect=['5', '1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_and_add_ui(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Calculator cleared.", output)
        self.assertIn("10.0 + 5.0 = 15.0", output)

    def test_calculator_ui_without_calculator(self):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            ui = CalculatorUI()
            ui.calculator = Calculator()
            ui.calculator.add(5.0, 3.0)
            ui.showMenu()
            self.assertIn("Current Result: 8.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_welcome_message(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Welcome to the Calculator!", mock_stdout.getvalue())

if __name__ == '__main__':
    unittest.main()