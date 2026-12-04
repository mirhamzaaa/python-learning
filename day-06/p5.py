slicing=[10,20,30,40,50,60,70,60,50]
print(slicing[0:3]) 
# this will print first three number in slicing list
print(slicing[6:])
# this will print last three element
print(slicing[2:6])
# this will print index 2 to index 5
print(len(slicing))
# this will print length of the slicing
result=slicing.count(60)
print(result)