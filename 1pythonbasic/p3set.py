#Set automatically removes duplicates
numbers = {10, 20, 20, 30, 30, 40}
print(numbers)
#set mutable or immutable
number = {10,20,8,0,5}
number.add(40);
number.remove(20);


a = {10, 20, 30}
b = {20, 30, 40}

# Union
print(a | b)

# Intersection
print(a & b)

# Difference
print(a - b)