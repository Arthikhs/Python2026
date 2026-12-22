# Basic function
def greet(name):
    print("Hello", name)

greet("Arthik")

# Function with return value
def add(a, b):
    return a + b

print(add(10, 20))

# Default parameter
def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Rahul")

# *args - multiple arguments
def total(*args):
    print(sum(args))

total(10, 20, 30)

# **kwargs - keyword arguments
def student(**kwargs):
    print(kwargs)

student(name="Arthik", age=22, course="Python")

# Lambda function
square = lambda x: x * x
print(square(5))
