def greet(name: str) -> str:
    return f"Hello, {name.title()}! Welcome to Python."


def calculate_area(length: int, width: int) -> int:
    return length * width


def check_number(number: int) -> str:
    if number > 0:
        result = "Positive"
    elif number < 0:
        result = "Negative"
    else:
        result = "Zero"

    return result


def calculate_price(price: float, tax: float = 0.08) -> float:
    result = price + (price * tax)
    return result


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def calculator(a, b, operation):
    if operation == "add":
        result = add(a, b)
    elif operation == "subtract":
        result = subtract(a, b)
    else:
        result = "Invalid operation"

    return result


print(calculator(10, 5, "add"))
print(calculator(10, 5, "subtract"))
print(calculator(10, 5, "multiply"))
