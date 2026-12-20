
# Example 1: Basic function

def greet():
    print("Welcome to GenAI learning!")

greet()


# Example 2: Function with parameters

def greet_user(name):
    print(f"Hello, {name}!")

greet_user("Amit")


# Example 3: Function with return

def calculate_total(price, quantity):
    total = price * quantity
    return total

result = calculate_total(500, 3)
print("Total:", result)


# Example 4: Default arguments

def introduce(name, role="AI Engineer"):
    print(f"My name is {name} and I am an {role}")

introduce("Amit")
introduce("Amit", "Python Developer")


# Example 5: *args - multiple positional arguments

def calculate_sum(*numbers):
    print("Numbers:", numbers)
    return sum(numbers)

print("Sum:", calculate_sum(10, 20, 30, 40))


# Example 6: **kwargs - multiple keyword arguments

def show_details(**details):
    for key, value in details.items():
        print(key, ":", value)

show_details(name="Amit", role="AI Engineer", experience=4)
