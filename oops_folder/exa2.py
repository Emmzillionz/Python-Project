class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def bark(self):
        print(self.name + " says Woof")

d1 = Dog("Becky", 12)
d1.bark()
