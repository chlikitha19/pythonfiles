#static methods = A method that belong to that class rather than any object from that class(instance)usually used for general utility functions 

#instance methods= best for operations on instances of the class (objects)
#static methods = best for utility functions that do not need access to calss data
class Employee:
    def __init__(self,name,position):
        self.name= name
        self.position= position 
#instance method
    def fet_info(self):
        return f"{self.name}={self.position}"   
#static method     
    @staticmethod
    def is_validposition(position):
        validposition= ["cook","manager","generalmanager","leader"]
        return position in validposition
person1 = Employee("aditya","teamleader")
person2 = Employee("anand","assistant manager")
print(person1.fet_info())
print(person2.fet_info())
print(Employee.is_validposition("manager"))
    