#@property = decorator used to defin a mehtod as a property (it can be accessed like an attribute )
# benefit : add additional logic when read,werte m or delete attributs 
# gieves you getter setter and deleter method

class Rectangle:
    def __init__(self,width,height):
        self._width = width
        self._height = height
        
    @property
    def width(self):
        return f"{self.width}cm"
    @property
    def height(self):
        return f"{self.height}cm"
    @width.setter
    def width(self,new_width):
        if new_width >0:
            self._width = new_width
        else:
            print("width must be greater than zero")

    @height.setter
    def height(self,new_height):
        if new_height >0:
            self._width = new_height
        else:
            print("height must be greater than zero")
rectangle= Rectangle(3,4)
print(rectangle.height(6))

