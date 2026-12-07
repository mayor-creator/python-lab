def greet_users(usernames: list[str]) -> None:
    if not usernames:
        print("Wee need to find some users!")
        return
    for user in usernames:
        if user.lower() == "admin":
            print(f"Hello, {user.title()} do you want today's report?")
        else:
            print(f"Welcome back, {user.title()}")


def check_usernames(current: list[str], requested: list[str]) -> None:
    taken = {name.lower() for name in current}
    for name in requested:
        if name.lower() in taken:
            print(f"{name} is taken, please create a new username!")
        else:
            print(f"{name} is available")


def ordinal(number: int) -> str:
    if 11 <= number % 100 <= 13:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(number % 10, "th")

    return f"{number}{suffix}"


current_users = ["juliette", "mike", "faith", "samuel", "believe"]
new_users = ["glory", "mayor", "faith", "dorcas", "mike"]

if __name__ == "__main__":
    greet_users(["juliet", "lucas", "julius", "admin", "glory", "dorcas", "mayor"])
    print()
    check_usernames(current=current_users, requested=new_users)
    print()
    for number in range(1, 31):
        print(ordinal(number))
