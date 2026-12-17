def add(a: int, b: int) -> int:
    """
    Return the sum of two numbers

    Args:
        a: number
        b: number

    Example
        add(4, 5) -> 9
    """
    return a + b


def subtract(a: int, b: int) -> int:
    return a - b


def multiply(a: int, b: int) -> int:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("can't divide by ZERO!")

    return a / b


def power(a: int, b: int) -> int:
    return a**b


def calculator():
    a = float(input("enter a number: "))
    b = float(input("enter a number: "))
    operation = input(
        "enter an operation such as add, subtract, multiply, divide or power: "
    )

    if operation == "add":
        return add(a, b)
    elif operation == "subtract":
        return subtract(a, b)
    elif operation == "multiply":
        return multiply(a, b)
    elif operation == "divide":
        return divide(a, b)
    elif operation == "power":
        return power(a, b)
    else:
        return "Invalid operation"


def calculate_price(price: float, tax: float) -> float:
    """
    Return the total cost of an item

    Args:
        price: float
        tax: float

    Example
        calculate_price(300.00, 0.25) -> 375.00
    """
    return round(price * (1 + tax), 2)


def calculate_average(grades: list) -> float:
    """
    Return the average of student grades

    Args:
        grades: list

    Example
       calculate_average([85, 90, 78, 92]) -> 86.25
    """
    average = sum(grades) / len(grades)
    return average


def get_grade(average: float) -> str:
    """
    Return the grade letter of a student grades

    Args:
        average: float

    Example
        get_grade(calculate_average([85, 90, 78, 92]))-> B
    """
    if average >= 90:
        result = "A"
    elif average >= 80:
        result = "B"
    elif average >= 70:
        result = "C"
    elif average >= 60:
        result = "D"
    else:
        result = "F"
    return result


def student_report(name: str, grades: list):
    """
    Return a student's report

    Args:
        name: str
        grades: list
    """
    if not grades:
        return "Students grade can't be empty"

    average = calculate_average(grades)
    grade = get_grade(average)

    return f"Student: {name}\nAverage: {average:.2f}\nGrade: {grade}"


def calculate_salary(basic_salary, bonus=0, tax_rate=10):
    percent_tax = tax_rate / 100
    total_salary = basic_salary + bonus
    final_salary_after_tax = total_salary - (total_salary * percent_tax)

    return round(final_salary_after_tax, 2)


def calculate_multiple_salaries(employees):
    salaries = {}

    for name, details in employees.items():
        basic = details["basic"]
        bonus = details["bonus"]
        tax = details["tax"]

        final_salary = calculate_salary(basic, bonus, tax)
        salaries[name] = final_salary

    return salaries


def is_even(number: int) -> bool:
    return number % 2 == 0


def factorial(number: int) -> int:
    if number < 0:
        raise ValueError("Number can't be a negative integers.")
    if number == 1 or number == 0:
        return 1
    else:
        return number * factorial(number - 1)


def is_prime(number: int) -> bool:
    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False
    return True


def count_words(text: str) -> int:
    return len(text.split())


def count_vowels(text: str) -> int:
    vowels = ["a", "e", "i", "o", "u"]
    count = 0

    for word in text.lower():
        if word in vowels:
            count += 1
    return count


def reverse_text(text: str):
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text

    return reversed_text
