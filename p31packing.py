#Tuple packing
student = "a",20,"b"
print(student)
#list packing
numbers = [10, 20, 30, 40]

print(numbers)


#function arguments packing useing *args
def add(*args):
    print(args)
    print(sum(args))

add(10, 20, 30, 40)