class animal:
    def eat(self):
        print("eating")
class dog(animal):
    def bark(self):
        print("barking")
class cat(animal):
    def abhi(self):
        print("abhi")        

d = dog()
c = cat()
d.eat()
d.bark()  
c.eat()
c.abhi()
