class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def Calculator(self):
        pass
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0

class CalculatorUI:
    def __init__(self, calculator: Calculator=None):
        self.calculator = calculator
    def CalculatorUI(self):
        pass
    def start(self) -> None:
        print("Welcome to the Calculator!")
        while True:
            self.showMenu()
            choice = input("Enter your choice: ")
            if choice == '6':
                print("Goodbye!")
                break
            self.performCalculation(choice)
    def showMenu(self) -> None:
        print(f"\nCurrent Result: {self.calculator.getResult()}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Exit")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    def performCalculation(self, choice: str) -> None:
        if choice == '5':
            self.calculator.clear()
            print("Calculator cleared.")
            return
        try:
            num1 = self.getNumberInput("Enter first number: ")
            num2 = self.getNumberInput("Enter second number: ")
            result = None
            op = ""
            if choice == '1':
                result = self.calculator.add(num1, num2)
                op = '+'
            elif choice == '2':
                result = self.calculator.subtract(num1, num2)
                op = '-'
            elif choice == '3':
                result = self.calculator.multiply(num1, num2)
                op = '*'
            elif choice == '4':
                result = self.calculator.divide(num1, num2)
                op = '/'
            else:
                print("Invalid choice. Please try again.")
                return
            print(f"{num1} {op} {num2} = {result}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

