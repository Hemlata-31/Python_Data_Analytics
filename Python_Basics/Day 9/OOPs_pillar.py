# Abstraction is the process of hiding the implementation details and showing only functionality to the user.
# In Python, we can achieve abstraction by using abstract classes and methods.
# abstract class is a class that cannot be instantiated and is meant to be subclassed. It can contain abstract methods, which are methods that are declared but contain no implementation.

class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.acc = True
        self.clutch = True
        print("Car started")

car1 = Car()
car1.start()


# Encapsulation is the process of wrapping data (attributes) and methods (functions) into a single unit called a class. It restricts direct access to some of the object's components, which can prevent the accidental modification of data. In Python, we can achieve encapsulation by using private attributes and methods.
# encapsulation is achieved by using access modifiers like public, protected, and private. 
# In Python, we use a single underscore (_) to indicate protected members and a double underscore (__) to indicate private members.