#Createing a list list1
list1=[1,4,3,6,4,2,2]
print(f"list1: {list1}")

#Appending in list1
list1.append(0)
print(f"After Appending : {list1}")

#slicing from 2 to end of list1
print(f"Sliced list: {list1[2: ]}")


#modifying list1
# list1[2]=[8,6,7]
list1.insert(0,67)
print(f"Modified list: {list1}")
 
#removing from list1
# list1.pop()
list1.pop(4) #giving index
list1.remove(2) #giving element
print(f"After removing: {list1}")

#Reversing list1
list1.reverse()
print(f"Reversed list: {list1}")

#Length of list
print("Length of list : ",len(list1))

#Looping in list
for list in list1:
    print(list)

#Sorted List
list1.sort()
print("Sorted list:", list1)




