class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

class Puppy(Dog):
    def play(self):
        print("Puppy is playing")

p1=Puppy()
p1.eat()
p1.bark()
p1.play()