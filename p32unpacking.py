numbers = [10, 20, 30]

a, b, c = numbers

print(a)
print(b)
print(c)



numbers = [10, 20, 30, 40, 50]

a, *b, c = numbers

print(a)
print(b)
print(c)


student = {"name": "Arthik", "age": 22}

new_student = {**student, "course": "Java"}

print(new_student)