#inheritance
class Animal:
    def sound1(self):
        print("Animal makes sound")
class Dog(Animal):
    def sound2(self):
        print("dog make's sound bow bow")
class Cat(Dog):
    def sound3(self):
        print("Cat make's sound like mew meww")

c=Cat()
c.sound1()
c.sound2()
c.sound3()
#Hybrid Inheritance
class A:
    def show1(self):
        print("Class A")

class B(A):
    def show2(self):
        print("Class B")

class C(A):
    def show3(self):
        print("Class C")

class D(B, C):
    def show4(self):
        print("Class D")

d = D()
d.show1()
d.show2()
d.show3()
d.show4()