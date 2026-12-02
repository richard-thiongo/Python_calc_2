import math


class Calculator:
    def __init__(self):
        self.operations = {}
        self.init()

    def init(self):
        """Initialize basic operations."""
        self.operations = {
            "+": lambda firstNumber, secondNumber: firstNumber + secondNumber,
            "-": lambda firstNumber, secondNumber: firstNumber - secondNumber,
            "*": lambda firstNumber, secondNumber: firstNumber * secondNumber,
            "/": lambda firstNumber, secondNumber: firstNumber / secondNumber,
        }

    def add_operation(self, operationSymbol, operationFunction):
        self.operations[operationSymbol] = operationFunction

    def addOperation(self, operationSymbol, operationFunction):
        self.add_operation(operationSymbol, operationFunction)

    def calculate(self, firstNumber, operationSymbol, secondNumber):
        if not isinstance(firstNumber, (int, float)) or not isinstance(secondNumber, (int, float)):
            print("Error: Both input values must be numbers.")
            raise TypeError("Both input values must be numbers")

        if operationSymbol not in self.operations:
            print("Error: Invalid operation symbol.")
            raise ValueError("Invalid operation symbol")

        try:
            return self.operations[operationSymbol](firstNumber, secondNumber)
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")
            raise
        except ValueError as error:
            print(f"Error: {error}")
            raise


def exponentiation(firstNumber, secondNumber):
    return firstNumber ** secondNumber


def squareRoot(firstNumber, secondNumber=None):
    if firstNumber < 0:
        raise ValueError("Cannot calculate the square root of a negative number")
    return math.sqrt(firstNumber)


def logarithm(firstNumber, secondNumber=None):
    if firstNumber <= 0:
        raise ValueError("Logarithm requires a number greater than zero")
    if secondNumber is not None and secondNumber != 0:
        if secondNumber <= 0 or secondNumber == 1:
            raise ValueError("Logarithm base must be greater than zero and not equal to one")
        return math.log(firstNumber, secondNumber)
    return math.log(firstNumber)


def getNumber(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Error: Please enter a valid number.")


def main():
    calculator = Calculator()
    calculator.add_operation("^", exponentiation)
    calculator.add_operation("sqrt", squareRoot)
    calculator.add_operation("log", logarithm)

    print("Available operations: +, -, *, /, ^, sqrt, log")

    while True:
        choice = input("Enter 'calculate' or 'exit': ").strip().lower()
        if choice == "exit":
            break
        if choice != "calculate":
            print("Error: Please enter 'calculate' or 'exit'.")
            continue

        firstNumber = getNumber("Enter the first number: ")
        operationSymbol = input("Enter the operation: ").strip()

        if operationSymbol in ("sqrt", "log"):
            secondNumber = 0
        else:
            secondNumber = getNumber("Enter the second number: ")

        try:
            result = calculator.calculate(firstNumber, operationSymbol, secondNumber)
            print("Result:", result)
        except (TypeError, ValueError, ZeroDivisionError, ArithmeticError) as error:
            continue


if __name__ == "__main__":
    main()
