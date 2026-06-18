#print hello world
print("hello world")
print("hii, guys")

#operators

a=10
b=20
#arithmetic operators
print("the sum of a and b ",a+b)
print("the difference of a and b ",a-b)
print("the product of a and b ",a*b)
print("the quotient of a and b ",a/b)
print("the modulus of a and b",a%b)
print("expnential of a ",a**2)
print("--------------------")
#logical operator
print((b>a) and (a<b))
print(a>b or b>a)
print(not(a<b))
print("-----------------------")

#bitwise operator

print(a&b) #bitwise and
print(a|b) #bitwise or
print(a^b) #bitwise xor
print(a<<1)  #bitwise  left shift
print(a>>1) #bitwise right shift

print("-------------------")
#comparison operator
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)
print("-----------------")

#identtity operator
num1=2
num2=4
num3=2

print(num1 is num2)
print(num2 is num3)
print(num1 is num3)

print(num3 is not num3)
print(num2 is not num1)
print("---------------------")
#membership operator

Animals=["cow","goat","lion"," tiger","buffalow","ox","bear"]
pet_animal = "cow"
wild_animal = "dear"
print(pet_animal in Animals)
print(wild_animal not in  Animals)

print("-------------------")

