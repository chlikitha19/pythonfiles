#mulitpleinheritance =  inherit form more than one parent class
#C(A,B) if c is the sub class then A and B are teh superclasses
#mulitlevelinheritance= inherit from a parent which inherits form another parent c(B)<--B(A)<----A

class Animal:##GRAND PARENT CLASS
    def __init__(self,name):
        self.name= name                                 #we need constructor to assign these attributes 
    def eat(self):
        print(f"all animals will eat {self.name}")
        
class Prey(Animal):                                           #PARENT CLASS -the animals which doesnot hunt
    def flee(self):
        print(f"this animal is fleeing  {self.name}")
class Predator(Animal):                                         #PARENT CLASS -the animals which hunt
    def hunt(self):
        print(f"this animal is hunting  {self.name}")
class Rabbit(Prey):                                                 #animal which doesnot hunt
    pass
class Hawk(Predator):                                               #animal which do only hunt
    pass
class Fish(Prey,Predator):                                             #animal which eat both hunted one and unhunted one
    pass

rabbit = Rabbit("buggy")
hawk = Hawk("tony")
fish = Fish("nemo")
hawk.hunt()
rabbit.flee()
fish.flee()
fish.hunt()
fish.eat()



