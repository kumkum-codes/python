
def greet():
    print("hello everyone")
    print("How Are you")
greet()

#function with arguments
print("==================")
def greet(name):
    print("hello",name)
greet("kumkum")

#function with two parametre using return keyword
def add(num1,num2):
 return num1+num2
result=add(30,20)
print(" the addition of num1 and num2 is :",result)

def sub(num1,num2):
    return num2-num1
result=sub(4,44)
print("the substraction of num1 and num2 is :",result)

def mul(num1,num2):
    return num1*num2
result = mul(11,22)
print("the multiplication of num1 and num2 is:",result)

def div(num1,num2):
    return num1/num2
result = div(40,2)
print("the division of num1 and num2 is :",result)    
print("====================")

#function of multiple parametre
def add(a,b,c):
    return a+b+c
result = add(22,10,2)
print("the sum of a,b and c is:",result)

def multiply(num1 ,num2,num3):
    return num1*num2*num3
result = multiply(11,22,2)
print(" the multiplication of num1,num2,and num3 is:",result)

print("=================")

#usinf prinyt()
def add(a,b,c):
    print(a+b+c)
add(2,3,4)

#arbitary value

def add(*num):
    sum=0
    for n in num:
        sum=sum+n        
    return sum
print(add(1,2,3,4,5,6,7,8,9,10))
print(add(50,100,150))
print(add(100,200))

# function without keyword argumnents

def greet(name,message):
    print("myself",name)
    print("message is:",message)
greet("kumkum","how are you?")

def student(name,classs,rollno,rank,city):
    print("student name:",name)
    print("student class:",classs)
    print("student rollno:",rollno)
    print("student rank:",rank)
    print("student city:",city)
student("kumkum",23,11,"purnia","10th")
# it is required to pass the arguments in the same order in which they are defined in the function, otherwise the values will be mismatched.you can avoid this problem by using keyword arguments
print("=====================")

# function with keyword arguments
def student(name,classs,rollno,rank,city):
    print("student name:",name)
    print("student class:",classs)
    print("student rollno:",rollno)
    print("student rank:",rank)
    print("student city:",city)
student(name="kumkum",rank=11,rollno=23,city="purnia",classs="10th")

# Global variable and local variable
# A global variable is defined outside any function and can be accessed anywhere.
x = 10 # This is a global variable

def greet():
    # A local variable is defined inside a function and can only be used within it.
    x = 20 # This is a local variable, it temporarily "shadows" the global x
    print("local x is:", x)

greet()
print("global x is:", x) # This prints the global x, which remains unchanged (10)

print("\n=====================")

# Nonlocal Variable Example
# The 'nonlocal' keyword is used inside nested (inner) functions.
# It allows the inner function to modify a local variable defined in the outer function.

def outer_function():
    y = 50 # This is a local variable belonging to outer_function
    
    def inner_function():
        nonlocal y # This tells Python we want to use the 'y' from outer_function, not create a new one
        y = 100 # This actually modifies the outer function's 'y'
        print("Inside inner_function, y is changed to:", y)
        
    print("Before calling inner_function, y is:", y)
    inner_function()
    print("After calling inner_function, y is now:", y)

outer_function()
print("====================")

# lambda function
# A lambda function is a small anonymous function.
# We must assign it to a variable to call it later, or call it immediately.

greet_lambda = lambda: print("hello kumkum")
greet_lambda() # Calling the lambda function
x=lambda:print("hio")
x()

double=lambda num:num*2
print(double(20))

multi=lambda a,b,c:a*b*c
print(multi(10,2,40))

#recursive function
def factorial(num):
    if num==1 or num==0:
        return 1
    else:
        return(num*factorial(num-1))
print("the factorial of 4 is:",factorial(4))
print("the factorial of 22 is:",factorial(22))