s
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

class Cat(Animal):
    def meow(self):
        print("Cat is meowing")

class Puppy(Dog, Cat):
    def play(self):
        print("Puppy is playing")


p = Puppy()

p.eat()
p.bark()
p.meow()
p.play()