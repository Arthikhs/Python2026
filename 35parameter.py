#positional
def add(a, b):
    print(a + b)

add(10, 20)

#default
def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Arthik")

#keyword
def student(name, age):
    print(name, age)

student(age=22, name="Arthik")

#variable length positional parameters
def add(*numbers):
    print(numbers)

add(10, 20, 30, 40)

#variable length keyword parameters
def student(**details):
    print(details)

student(name="Arthik", age=22, city="Bangalore")