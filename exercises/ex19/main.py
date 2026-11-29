def combine_numbers(num_1: list[int], num_2: list[int]) -> list[int]:
    num_1.extend(num_2)
    return num_1


a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]


def remove_duplicates(numbers: list[int]) -> list[int]:
    unique_numbers = []
    for number in numbers:
        if number not in unique_numbers:
            unique_numbers.append(number)

    return unique_numbers


result = combine_numbers(a, b)
print(remove_duplicates(result))
