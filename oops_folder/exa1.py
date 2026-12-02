class Person:
    def __init__(self,name,age = 36):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and age {self.age}")

p1 = Person("John",22)
p1.greet()