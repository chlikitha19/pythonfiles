#super()= function used in a child class to call methods from a parent  class (superclass).
#         allows you to extend the functionality of the inherited methods
class Shape:#PARENT CLASS
    def __init__(self,colour,is_filled):
        self.colour= colour
        self.is_filled = is_filled
class Circle(Shape):
    def __init__(self,colour,is_filled,radius):
        super().__init__(colour,is_filled)
        self.radius = radius
class Square(Shape):
    def __init__(self,colour,is_filled,side):
        super().__init__(colour,is_filled)
        self.side = side
class Triangle(Shape):
    def __init__(self,colour,is_filled,width,height):
        super().__init__(colour,is_filled)
        self.width = width
        self.heigth = height
circle= Circle("red",True,5)
square=Square("blue",True,5)
triangle=Triangle("grey",True,6,10)
print(square.colour)
print(triangle.width)