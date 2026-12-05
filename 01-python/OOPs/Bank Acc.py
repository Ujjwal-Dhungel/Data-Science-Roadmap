#encapsulation
class Student:
    def __init__(self):
        self.__name = "Ram"
    # Getter method
    def get_name(self):
        return self.__name
    # Setter method
    def set_name(self, name):
        self.__name = name

s = Student()
# Getting value
print("Name:", s.get_name())
# Setting value
s.set_name("Shyam")
# Getting updated value
print("Updated Name:", s.get_name())


#public protected private
class Bank:
    def __init__(self):
        self.__balance = 1000
    def deposit(self, amount):
        self.__balance += amount
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")
    def display(self):
        print("Balance:", self.__balance)


b = Bank()
b.deposit(500)
b.withdraw(200)
b.display()