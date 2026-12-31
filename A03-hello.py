age = 25
if age > 18:
    print("good to enter")

temperature = 31
if temperature > 30:
    print("It's hot!")
    print("Turn on AC")

# CORRECT - consistent 4 spaces
score = 100
if score > 90:
    print("A grade")
    if score == 100:
        print("Perfect!")


def calculate_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total


shopping_cart = [
    {"name": "apple", "price": 0.5, "quantity": 6},
    {"name": "banana", "price": 0.3, "quantity": 8},
]
print(calculate_total(shopping_cart))

is_student = True
myname = "a"
classa = 8

# Good Python style
first_name = "Alice"
user_age = 25
is_logged_in = True
shopping_cart_total = 49.99


"""
This is a multi-line comment.
It can span several lines.
Great for longer explanations.
"""


def calculate_tip(bill):
    """
    Calculate 20% tip for a restaurant bill.
    Takes the bill amount and returns the tip.
    """
    return bill * 0.20


for item in range(2, 9, 3):
    print(f"Hello, {item} How are you?")

has_ticket = True
age = 25

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")

for item in range(3):
    print("Hello", "how are you?")

numbers = [3, 1, 4, 1, 5, 9]

# Information
print(len(numbers))  # 6 (length)
print(numbers.count(1))  # 2 (count occurrences)
print(numbers.index(4))  # 2 (find position)

# Sorting
numbers.sort()  # Sort in place
print(numbers)  # [1, 1, 3, 4, 5, 9]

numbers.reverse()  # Reverse order
print(numbers)  # [9, 5, 4, 3, 1, 1]

# Copy
# new_list = numbers.copy()  # Create a copy
# new_list.append(99)
# print(numbers)
# print(new_list)

new_list = numbers
new_list.append(99)
print(numbers)
print(new_list)


def check_weather():
    temperature = 25
    if temperature > 30:
        print("It's hot!")
    else:
        print("Nice weather!")


# Use the function
check_weather()
