#create a set 
my_set = {1,2,3,4,5,6,7,8,9,10}
print(my_set)
#check length of set
print(len(my_set))
#print type of set
print(type(my_set))
#aa elemeny to a set
my_set.add(11)
my_set.add(12)
print("after adding my set",my_set)
#update with multiple elements
my_set.update([13,14,15,16,17,18,19,20])
print(my_set)
#remove elements from set
my_set.remove(1)
my_set.discard(5)
print(my_set)
my_set.pop()
print(my_set)
#clear set
my_set.clear()
print("after clearing my set",my_set)

#set with some operation
s1={1,2,3,4,5}
s2={4,5,6,7,8,9}
print(s1|s2)
print(s1&s2)
print(s1-s2)
print(s1^s2)



