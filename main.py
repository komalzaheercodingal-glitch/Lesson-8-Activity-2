# Write a program to create a set and perform the mentioned operations on that set

set1 = {1,2,3,4,5,5,1}
# creating a set
print("Creating a set : ", set1)

set1.add(9)
print("Updated the set by adding 9 in it : ", set1)

set2 = {11,13,15,17,19}

print("Set1 : ", set1)
print("Set2 : ", set2)

#  lets go for difference and symmetric difference between both sets

print(" Difference : ", set1.difference(set2))
print("Symmetric Difference : ", set1.symmetric_difference(set2))
