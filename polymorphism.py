#polymorphism = greek word tahat mean tso "hava many forms or faces"           poly means many morphe means forms
# two ways to achieve polymorphisms
#1. inehritance = an object could be treated of the same tyep as a parent class
#2."duck typing"= object must have necessary attributes/methods

from abc import ABC ,abstractmethod
import math
class Shape:
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius= radius
    def area(self):
        return math.pi*self.radius**2  
class Square(Shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        return self.side*self.side  
class Triangle(Shape):
    def __init__(self,base,height):
        self.base = base
        self.height = height
    def area(self):
        return 0.5*self.base*self.height  

shapes = [Circle(5),Square(4),Triangle(3,4)]
for shape in shapes:
    print(shape.area())