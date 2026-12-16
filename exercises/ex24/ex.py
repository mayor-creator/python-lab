table = input("What is the number of people coming for dinner? ")
table = int(table)

if table >= 8:
    print("You'll have to wait for a table!")
else:
    print("table is ready for you.")


active = True
while active:
    number = input("Enter a number to determine if it's a multiple of 10: ")
    if str(number) == "quit":
        active = False
    elif int(number) <= 0:
        print("Enter a number greater than 0")
    elif int(number) % 10 == 0:
        print("yes")
    else:
        print("no")


prompt = "\nPlease enter the name of a city you have visited!:"
prompt += "\nEnter 'quit' to end the program. "

while True:
    city = input(prompt)

    if city.strip().lower() == "quit":
        break
    else:
        print(f"I'd love to go to {city.title()}")


current_number = 0
while current_number <= 10:
    current_number += 1
    if current_number % 2 == 0:
        continue

    print(current_number)


pizza_toppings_prompt = (
    "Enter a series of pizza toppings or 'quit' to end the program: "
)

pizza_toppings = []

while True:
    pizza = input(pizza_toppings_prompt)

    if pizza == "quit":
        break
    else:
        print("Adding topping to the pizza")
        pizza_toppings.append(pizza)


print(pizza_toppings)


movie_ticket_price = 0

while True:
    age = input("Enter your age to purchase your movie ticket: ")
    age = int(age)

    if age <= 0:
        break

    elif age < 3:
        price = 0
    elif age < 12:
        price = 10
    else:
        price = 15

    print(f"The cost of the movie ticket is ${price:.2f}")


unconfirmed_users = ["alice", "brian", "candace"]
confirmed_users = []

while unconfirmed_users:
    current_users = unconfirmed_users.pop()

    print(f"Verifying user: {current_users.title()}")
    confirmed_users.append(current_users)

print("\nThe following users have been confirmed: ")
for confirmed_user in confirmed_users:
    print(confirmed_user.title())

print()

pets = ["dog", "cat", "dog", "goldfish", "cat", "rabbit", "cat"]
print(pets)

while "cat" in pets:
    pets.remove("cat")

print(pets)


responses = {}

polling_active = True

while polling_active:
    name = input("What is your name?: ")
    response = input("What is your favorite programming language?: ")

    responses[name] = response

    repeat = input("Would you like to let another person respond? (yes / no) ")
    if repeat.lower() == "no":
        polling_active = False


print(responses)
