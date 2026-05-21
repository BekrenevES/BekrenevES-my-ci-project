def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
print(add(5, 3))
print(subtract(10, 4))
print(divide(8, 2))
