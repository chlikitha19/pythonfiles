#class methods = allow operations realted to the class itself 
#                take (cls ) as the first parameter , which  represents the class itself
#INSTANCE METHODS = best for oeprations on instances of the class (objects) 
#STATIC METHODS = best for utility functions that do not need access to class data
#CLASS METHODS =  best for class-level data or require access to the class itself
class Student:
    count = 0
    totalgpa=0
    
    def __init__(self,name,gpa):
        self.name = name
        self.gpa = gpa
        Student.count+=1
        Student.totalgpa+=gpa
    def get_info(self):
        return f"{self.name} : {self.gpa}"
    @classmethod
    def avg_gpa(cls):
        return f"average gpa is : {Student.totalgpa/Student.count:.2f}"
    @classmethod
    def get_count(cls):
        return f"total no of students :{cls.count}"
student1 = Student("bro",9.80)
student2 = Student("code",8.9)
student3 = Student("hari",9.99)
student4 = Student("annee",9.35)
print(student1.get_info())
print(student2.get_info())
print(Student.get_count())
print(Student.avg_gpa())