class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def getsalary(self):
        print("salary is:", self.salary) 
class Manager(Employee):
    def getjobtitle(self):
        print("job title is manager")
if __name__ == "__main__":
    # Example usage to verify inheritance and methods
    emp = Employee("Alice", 55000)
    emp.getsalary()
    mgr = Manager("Bob", 80000)
    mgr.getsalary()
    mgr.getjobtitle()
    
# The parent class representing a general TV
class tv:
    # Constructor method to initialize a new tv object
    def __init__(self, brand="generic", p=20000, s=32):
        self.vol = 0
        self.brand = brand
        self.price = p
        self.size = s
    
    # Method to increase volume
    def volup(self):
        self.vol += 1
        return self.vol
        
    # Method to decrease volume
    def voldown(self):
        self.vol -= 1
        return self.vol 

# Child class inheriting from tv
class BrandedTv(tv):
    # Method to update the brand
    def setBrand(self, brand):
        self.brand = brand

    # Constructor method for BrandedTv, calling the parent's constructor using super()
    def __init__(self, brand="generic", p=20000, s=32):
        super().__init__(brand, p, s)

# object creation of brandedtv using constructor
sony = BrandedTv("sony", p=40000, s=36) 

# Calling methods on the object
sony.volup()
sony.volup()
sony.volup()
print(sony.vol)
print(sony.brand)
print(sony.price)
print(sony.size)


