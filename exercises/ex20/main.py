def message(name: str) -> str:
    """Returns the name of a person with a question."""
    return f"Hello {name.title()}, would you like to learn some Python today? "


print(message("mayor"))


def famous_quote(quote: str, name: str) -> str:
    """Returns a quote said by a famous person"""
    return f'{name.title()} once said, "{quote}."'


print(
    famous_quote(
        name="Dr Kwame Nkrumah",
        quote="I am not an African because I was born in Africa but because Africa was born in me",
    )
)

print(famous_quote("less is more", "Ludwig Miles van der rohe"))


def number_eight(num: int, symbol: str) -> int:
    """Returns a computed operand that always result in 8."""
    if symbol == "+":
        return num + (8 - num)
    elif symbol == "-":
        return num - (num - 8)
    elif symbol == "*":
        if num == 0:
            raise ValueError("No number multiplied by 0 gives 8.")
        return num * (8 / num)


print(number_eight(14, "+"))
print(number_eight(10, "-"))
print(number_eight(12, "*"))
print(number_eight(-5, "+"))
