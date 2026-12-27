def add(a, b):
    print(a + b)

add(10, 20)



def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Arthik")



def student(name, age):
    print(name, age)

student(age=22, name="Arthik")


def add(*numbers):
    print(numbers)

add(10, 20, 30, 40)


def student(**details):
    print(details)

student(name="Arthik", age=22, city="Bangalore")