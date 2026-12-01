def friends(names: list[str]) -> None:
    "Returns a list of names with the first letter capitalized"
    titled = []
    for name in names:
        titled.append(name.title())
    return titled


people = ["mayor", "julius", "juliet", "gloria", "michael"]


def greeting_friends() -> None:
    """ "Print out names with a greeting message"""
    for name in friends(people):
        print(f"Bonjour, {name} ca va?")


# greeting_friends()


def invitation(names: list[str]) -> None:
    """Prints out the names of people invited to a party and uninvited person"""
    guests = []
    uninvited_guests = []
    for name in names:
        if name.lower() == "mayor":
            uninvited_guests.append(name)
            guests.append("believe")
        else:
            guests.append(name)

    for guest in guests:
        print(f"{guest.title()}, you're invited to the Xmas party!!!")

    for uninvited in uninvited_guests:
        print(f"{uninvited.title()}, can't make it to the party")


invitation(people)

# number list comprehension that returns only the even numbers in a list
numbers = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print([num for num in numbers if num % 2 == 0])
