colors=["red","yelloe","green","teal","mustard"]
for color in colors:
    print(color)

animals=["cat","dog","tiger","lion","Zebra"]
for animal in animals:
    print(animal)
#using range function
for x in range(10):
    print(x)

    for z in (10,2,2): #error print 10 2 2
        print(z)

    #break statements
    country = ["India","China","Nepal","America"]
    for A in country:
        if A =="Nepal" :
           break
        print(A)

#continue statements
for B in country:
    if B=="China" or B == "Nepal":
      continue
    print(B)

#pass statement
Numbers=[1,2,3,4,5]
for num in Numbers:
    pass

