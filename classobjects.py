class tenth:
    students_passyear = 2024
    no_ofstudents = 0
    
    def __init__(self,rollno,name,age):
        self.rollno = rollno
        self.name = name
        self.age = age
        tenth.no_ofstudents+=1
    def printin_profile(self):
        print(f"{self.rollno} {self.name} {self.age} passoutyear {tenth.students_passyear}")
    
    @staticmethod
    def printint():    
        print("iam static method")
    
        
student1 = tenth(1,"likitha", 19)
student2 = tenth(2,"lusi",20)
student3 = tenth(3,"yiran",20)
student4 = tenth(4,"yang",19)
student1.printin_profile()
student2.printin_profile()
student3.printin_profile()
student4.printin_profile()
print(f"no of students : {tenth.no_ofstudents}")
tenth.printint()