#class variables:shared among all instances of a class 
# defined outside teh constructor 
#allow you to share data among all objects creasted form that class
class Student:
    class_year= 2024#CALSS VARIABLE
    num_students = 0
    def __init__(self,name,age):
        self.name = name
        self.age = age
        Student.num_students+=1
        
        
student1=Student("likitha",19)#objects
student2=Student("aanee",20)
student3=Student("luzi",21)
student4= Student("yiran",18)

print(student1.age)
print(student1.name)
print(Student.class_year)#it is the class variable directley accessing from the class we can also accesses from the object like student1.class_year
print(f"no of students :{Student.num_students}")
