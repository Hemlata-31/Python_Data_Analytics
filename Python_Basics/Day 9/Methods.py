class Student:
    college_name = "ABC College"  
    def __init__(self, fullname, grade, age):
        self.fullname = fullname # obj attribute > class attribute
        self.grade = grade
        self.age = age

    def display_student_info(self):
        print(f"Name: {self.fullname}, Grade: {self.grade}, Age: {self.age}")

s1 = Student("John Doe", "10th Grade", 15)  # This will automatically call the constructor 
s1.display_student_info()