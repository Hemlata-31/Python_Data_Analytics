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


# Static Methods: Static methods are methods that belong to the class rather than an instance of the class(object)
# They do not require access to instance-specific data and can be called on the class itself. 
# Static methods are defined using the @staticmethod decorator.
# Class level methods that don't use self or cls parameters.
# Decorators allow us to modify the behavior of functions or methods without changing their code.

class Student:
    college_name = "ABC College"  
    def __init__(self, fullname, grade, age):
        self.fullname = fullname # obj attribute > class attribute
        self.grade = grade
        self.age = age

    def display_student_info(self):
        print(f"Name: {self.fullname}, Grade: {self.grade}, Age: {self.age}")
        

    @staticmethod
    def get_college_name():
        return Student.college_name

s2 = Student("Mayra", "10th Grade", 16)
s2.display_student_info()
print(s2.get_college_name())