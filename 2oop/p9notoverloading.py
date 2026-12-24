class Calculator:
    def add(self, *args):
        return sum(args)

obj = Calculator()

print(obj.add(10, 20))
print(obj.add(10, 20, 30))
print(obj.add(10, 20, 30, 40))

class Calculator:
    def add(self, a, b, c=0):
        return a + b + c

obj = Calculator()

print(obj.add(10, 20))
print(obj.add(10, 20, 30))