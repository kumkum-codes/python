#if statement
number=11
if number >10:
  print("this is true statement")
  

  # if-else statements

  if number>=0:
    print("this is postive number")
  else:
    print("thgis is negative number")

#elif statement
Score=70

if Score >= 90:
    print("grade is A")
elif Score >= 80:
    print("grade is B")
elif Score >= 70:
    print("grade is C")
else:
    print("grade is F")

#nested if -else
age = 21
income = 20000
if age >=18:
  print("you  are eligible ")
  if income >= 30000:
    print("you are qualified for loan")
  else:
    print(" you are not qualified for loan")
else:
  print("you are not eligible")

#ternary if-else
age=21
print("adult"if age>=18 else"minor")


