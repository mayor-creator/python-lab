usernames = ["juliet", "lucas", "julius", "admin", "glory", "dorcas", "mayor"]
# usernames = []

if usernames:
    for user in usernames:
        if user.lower() == "admin":
            print(f"Hello, {user.title()} do you want today's report?")
        else:
            print(f"Welcome back {user.title()}.")
else:
    print("We need to find some users")

print()

current_users = ["juliette", "mike", "faith", "samuel", "believe"]
new_users = ["glory", "mayor", "faith", "dorcas", "mike"]

for new_user in new_users:
    if new_user.lower() in current_users:
        print(f"{new_user} is taken, please create a new username!")
    else:
        print(f"{new_user} is available")

print()

ordinal_numbers = list(range(1, 10))
for number in ordinal_numbers:
    if number == 1:
        position = f"{number}st"
    elif number == 2:
        position = f"{number}nd"
    elif number == 3:
        position = f"{number}rd"
    else:
        position = f"{number}th"

    print(position)
