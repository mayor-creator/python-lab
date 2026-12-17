from func import (
    add,
    calculate_multiple_salaries,
    calculate_salary,
    count_vowels,
    count_words,
    factorial,
    is_even,
    is_prime,
    reverse_text,
)
from func import calculate_price as cost

result = add(5, 4)
# print(result)

result = add(17, 18)
# print(result)

sneaker_price = cost(300.00, 0.25)
# print(f"The total cost of the sneakers: ${sneaker_price}")

# john = student_report("John", [85, 90, 78, 92])
# print(john)


# result = calculator()
# print(result)


salary_1 = calculate_salary(50000, bonus=5000, tax_rate=15)
# print(salary_1)
salary_2 = calculate_salary(85500)
# print(salary_2)

employees = {
    "John": {"basic": 50000, "bonus": 5000, "tax": 15},
    "Mary": {"basic": 60000, "bonus": 3000, "tax": 10},
    "Peter": {"basic": 40000, "bonus": 2000, "tax": 5},
}

print(calculate_multiple_salaries(employees))

print(is_even(24))

print(factorial(4))
print(factorial(0))
print(factorial(7))
print(factorial(1))

print(is_prime(3))
print(is_prime(2))
print(is_prime(1))
print(is_prime(17))

print(count_words("Hello world"))
print(count_vowels("Hello world"))
print(reverse_text("Hello world"))
