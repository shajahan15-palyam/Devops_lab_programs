from abc import ABC, abstractmethod

class Operation(ABC):
    @abstractmethod
    def calculate(self, a, b):
        pass


class Add(Operation):
    def calculate(self, a, b):
        return a + b


class Subtract(Operation):
    def calculate(self, a, b):
        return a - b


class Multiply(Operation):
    def calculate(self, a, b):
        return a * b


class Divide(Operation):
    def calculate(self, a, b):
        return a / b


class Calculator:
    def __init__(self, operation: Operation):
        self._operation = operation

    def calculate(self, a, b):
        return self._operation.calculate(a, b)


if __name__ == "__main__":
    add_calc = Calculator(Add())
    print("10 + 5 =", add_calc.calculate(10, 5))

    subtract_calc = Calculator(Subtract())
    print("10 - 5 =", subtract_calc.calculate(10, 5))

    multiply_calc = Calculator(Multiply())
    print("10 * 5 =", multiply_calc.calculate(10, 5))

    divide_calc = Calculator(Divide())
    print("10 / 5 =", divide_calc.calculate(10, 5))