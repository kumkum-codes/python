# Class definition for Employee objects
class Employee:
    # Class attribute with default salary value
    salary = 0

    # Store the salary value in this object instance
    def setsalary(self, salary):
        self.salary = salary

    # Print the salary stored in this object instance
    def getsalary(self):
        print("salary is:", self.salary)

# Create two Employee objects
emp1 = Employee()
emp2 = Employee()

# Set salary values for each employee instance
emp1.setsalary(50000)
emp2.setsalary(40000)

# Print the salary for each employee instance
emp1.getsalary()
emp2.getsalary()
print("===================")

# Create object of class using constructor
class Employee:
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department
        self.salary = 0

    def setsalary(self, salary):
        self.salary = salary

    def getsalary(self):
        print("salary is:", self.salary)

# Create Employee objects using the constructor
emp1 = Employee("john", 24, "IT")
emp1.setsalary(40000)
emp1.getsalary()

emp2 = Employee("jane", 30, "HR")
emp2.setsalary(70000)
emp2.getsalary()
print("===================")