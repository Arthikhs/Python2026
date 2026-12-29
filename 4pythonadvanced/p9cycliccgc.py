import gc

class Student:
    pass

a = Student()
b = Student()

a.friend = b
b.friend = a

del a
del b

print("Garbage collection started")

gc.collect()

print("Garbage collection completed")