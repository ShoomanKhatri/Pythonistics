class Animal:
    def __init__(self,name):
        self.name = name

    def sound(self):
        print("Animal makes sound")

    def eat(self):
        print("Animal is eating.")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

    def sound(self):
        print("Dog is woofing")

    def __init__(self,name):
        super().__init__(name)

d1 = Dog("tommy")
# d1.eat()
# d1.bark()
# d1.sound()
