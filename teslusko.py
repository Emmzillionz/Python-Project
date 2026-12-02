class Student:
    def __init__(self,name,rollno):
        self.name = name
        self.rollno = rollno
        self.Lap = self.Laptop()
        
    def get_cred(self):
        print(self.name,self.rollno)
        self.Lap.get_cred()
        
    class Laptop:
        def __init__(self):
            self.brand = 'brand'
            self.ram = 'ram'
            self.gpu = 'gpu'
                
        def get_cred(self):
            print(self.brand,self.ram,self.gpu)
    # l1 = Laptop('Techno',8,'core i5')
    # l1.get_cred()
s1 = Student('emma',2)
s2 = Student('Felix', 8)

wed = Student.Laptop()
# print(wed.brand)
# s2.get_cred()

class a:
    def feature1(self):
        print("feature1 is running")
        
    def feature2(self):
        print("feature2 is running")

class b(a):
    def feature3(self):
        print("feature3 is slow down")
        
    def feature4(self):
        print("feature4 is stop")

a1 = a()
a1.feature2()
b1 = b()
b1.feature3
