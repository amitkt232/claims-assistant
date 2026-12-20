
# Example 1: Creating a class

class Employee:

    # Constructor
    def __init__(self, name, role, experience):
        self.name = name
        self.role = role
        self.experience = experience

    # Method
    def show_details(self):
        print("Name:", self.name)
        print("Role:", self.role)
        print("Experience:", self.experience)


# Creating an object
employee1 = Employee("Amit", "AI Engineer", 4)

# Calling the method
employee1.show_details()
