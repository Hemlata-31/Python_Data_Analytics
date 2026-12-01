# Constructor in Python is a special method that is automatically called when an object of a class is created. 
# It is used to initialize the attributes of the class. 
# The constructor method in Python is defined using the `__init__` keyword.
# constructor take self as the first parameter, which refers to the instance of the class being created.
# It is used to set the initial state of the object by assigning values to its attributes.

class Student:
    college_name = "ABC College"  # Class attribute, common for all instances of the class

    # Default constructor
    def __init__(self):
        print("Default constructor called. No parameters provided.")
    
    # Parameterized constructor
    def __init__(self, fullname, grade, age):
        self.fullname = fullname # obj attribute > class attribute
        self.grade = grade
        self.age = age

s1 = Student("John Doe", "10th Grade", 15)  # This will automatically call the constructor 
print(s1.fullname, ",", s1.grade, ",", s1.age)

s2 = Student("Jane Smith", "11th Grade", 16)  # This will also call the constructor 
print(s2.fullname, ",", s2.grade, ",", s2.age)

# Class and instance attributes can be accessed using the dot notation.
# They are different for each instance of the class, allowing each object to maintain its own state.
# like we use self.name beacuse every student has different name, grade and age. So we use self to refer to the instance of the class.
# they are an instance attributes because they are specific to each instance of the class. Each object created from the class can have its own unique values for these attributes.
# the thing which is common we make it class attribute like school name, school address etc. because they are common for all students.
