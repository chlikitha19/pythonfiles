# object = A bundle of related attributes (variables) and methods (funcitons)
# ex : phone,cup,book
#you need a class to create many objects
# class = blueprint used to design the structured and layout of an object

from objectclass1 import Car
car1=Car("bmw",2025,"yellow",False)
car2 =Car("tata",2023,"red",True)

print(car1.model)
car1.drive()
car2.stop()