#Polymorphism
class Shape:
    def area(self):
        print("Area of shape")
class Rectangle(Shape):
    def area(self):
        l = 10
        b = 5
        print("Rectangle area =", l * b)
class Circle(Shape):
    def area(self):
        r = 7
        print("Circle area =", 3.14 * r * r)

r = Rectangle()
c = Circle()
r.area()
c.area()