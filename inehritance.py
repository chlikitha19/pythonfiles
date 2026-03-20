#Inheritance =Allwos a class to inherit attirbutes and methods from another class
#helps with codes reusbility and extensiblity
#class child(parent)
class Animal:
    def __init__(self,name):#constructor
        self.name = name#name attribute
        self.is_alive = True
    def eat(self):#methods
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is sleeping")
        
class Dog (Animal):# the dog class is going to inherite all of the attributes and methods from teh parent Animal
    def speak(self):
        print("booww")
class Cat(Animal):
    def speak(self):
        print("meow")
class Cow(Animal):
    pass
dog =Dog("scooby")
cat = Cat("mickey")
cow = Cow("denny")
print(dog.name)
print(dog.is_alive)
dog.eat()
dog.sleep()
dog.speak()

#inheritance helps in writing the code only once and not copyit for every single class we can write and change the class in one place 