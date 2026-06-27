

class Calculator:
    def __init__(self, value=0):
        self.value = value

    def clear(self):
        self.value = 0

    def add(self, a, b=None):
        if b is not None:
            self.value = a + b
        else:
            self.value += a
        return self.value

    def subtract(self, a, b=None):
        if b is not None:
            self.value = a - b
        else:
            self.value -= a
        return self.value

    def multiply(self, a, b=None):
        if b is not None:
            self.value = a * b
        else:
            self.value *= a
        return self.value

    def divide(self, a, b=None):
        if b is not None:
            if b == 0:
                raise ValueError("Cannot divide by zero")
            self.value = a / b
        else:
            if self.value == 0:
                raise ValueError("Cannot divide by zero")
            self.value /= a
        return self.value
