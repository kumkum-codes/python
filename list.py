# python list
names =["shivani","ritu","priya","kanak"]
num=[1,2,3,4,[5,6,7,8,[9]],11,[12,[13,14]]]
print(names)
print(type(names)) #type of the sequence
print(len(names))
print(len(num)) #print lenthe of the list

print("------------------------")
# acces the elements using indexing
print(names[0])
print(names[1])
print(names[2])
print(names[3])

print(num[4][4][0])
print(num[6][1][1])
print(num[6][0])
print(num[6])
print("------------")
# Negative indexing
print(names[-1])
print(names[-2])
print(names[-3])
print(names[-4])
print(num[-1][-1][-1])
print(num[-1][-1][-2])
print(num[-1][0])
print(num[-1])
print(num[-3][-1])
print(num[-3][-3])

#slicing
print(num[1:3])
print(num[1:])
print(num[3:6])
print(num[3:])
print(num[5:7])
print("-------------------")


#add a elements using append
names.append("shiva")
print(names)
names.extend(["ram ","harish",11,35,"harsh"])

#add new elements at specific index position
names.insert(2,"moni")
print(names)
num.insert(3,3355)
print(num)
print("------------")

names.remove("shiva")
print(names)

#po() method remove a last element in the list
even = [2,4,6,8,10,12,14,16,18,20]
print(even)
print("============================")

print(even.pop()) #remove automatically last element in the list
print(even)

print("============================")

print(even.pop(2)) #remove specific index elements
print(even)
print("============================")

#del keyword use for remove one or more elements
x=[1,2,3,4,5,6,8,7]
print(x)

for num in x: # iteration of list
    print(num)


print("============")

del x[2]

print(x)
print("============")

del x[2:7]
print(x)
print("============")
# list comperhension
result=[num+2 for num in x]
print(result)
 


