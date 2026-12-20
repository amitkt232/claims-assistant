
# Example 1: Type hints for variables

name: str = "Amit"
experience: int = 4
salary: float = 12.5
is_employed: bool = True

print(name, experience, salary, is_employed)


# Example 2: Type hints in a function

def greet_user(name: str) -> str:
    return f"Hello, {name}!"

message = greet_user("Amit")
print(message)


# Example 3: Function with multiple types

def calculate_total(price: float, quantity: int) -> float:
    return price * quantity

total = calculate_total(500.0, 3)
print("Total:", total)


# Example 4: List type hint

def display_skills(skills: list[str]) -> None:
    for skill in skills:
        print(skill)

display_skills(["Python", "RAG", "LangChain"])


# Example 5: Optional value

def get_user_name(name: str | None) -> str:
    if name is None:
        return "Guest"
    return name

print(get_user_name("Amit"))
print(get_user_name(None))
