#class and object
class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f"Name is {self.name} and Age is {self.age}")
s=Student("Ujjwal",20)
s.display()