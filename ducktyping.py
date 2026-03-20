#"ducktyping"=another way to acheive polymorphism besides inheritance 
#             object must haave the minimum necessary attributes/methods
#             "if it looks like a duck and quacks like a duck ,it must be a duck

class Animal:
    if_alive = True
    
class Dog(Animal):
    def speak(self):
        print(" says boww")
        
class Cat(Animal):
    def speak(self):
        print(" says meoww")
    
class Car:
    if_alive=False
    def speak(self):
        print( " makes horn ")
        
animals = [Dog(),Cat(),Car()]
for animal in animals:
    animal.speak()
    print(animal.if_alive)
    