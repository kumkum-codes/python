
# tuple are immutable so we can't modify them 
#some rare features of tuples are
#1.tuples are ordered
#2.tuples are indexed
#3.tuples are alloe duplicates
#4 tuples are immutable


tuple1 = (1,2,3,4,5,6,7,8,9)
print(type(tuple1))
print(len(tuple1))
print("===============")

#acces the elements in tuple
# indexing
print(tuple1[0])
print(tuple1[2])
print(tuple[3])
# Negative indexing
print(tuple1[-1])
print(tuple1[-2])
print(tuple1[-3])
print(tuple1[-5])
#slicing
print(tuple1[1:7])
print(tuple1[5:9])
print(tuple1[2:])
print(tuple1[:])
print(tuple1[-1:-7])
print(tuple1[-4:-2])
print(tuple1[-9:-4:-1])
print("===============")

#iteration of tuple 
for num in tuple1:
    print(num)
