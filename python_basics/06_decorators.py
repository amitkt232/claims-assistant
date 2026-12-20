
# Step 1: Create a decorator

def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


# Step 2: Create a normal function

@my_decorator
def generate_response():
    print("Generating AI response...")


# Step 3: Call the function

generate_response()



def log_execution(func):

    def wrapper(*args, **kwargs):
        print("Function started")

        result = func(*args, **kwargs)

        print("Function completed")
        return result

    return wrapper


@log_execution
def add_numbers(a, b):
    return a + b


result = add_numbers(10, 20)
print("Result:", result)
