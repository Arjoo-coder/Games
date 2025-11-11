import numpy as np

a1 = np.array([1,2,3,4])
a2 = np.array([9,7,3,4])

print("\nOriginal Array : ")
print("Array 1 = ",a1)
print("Array 2 = ",a2)

#vstack
print("\nvstack")
print(np.vstack((a1,a2)))

#hstack
print("\nhstack")
print(np.hstack((a1,a2)))

#column_stack
print("\ncolumn_stack")
print(np.column_stack((a1,a2)))

#sum 
print("\nsum axis = 1")
print(np.sum([a1,a2], axis = 1))

#sum 
print("\nsum axis = 0")
print(np.sum([a1,a2], axis = 0))

#sum 
print("\n Without axis")
print(np.sum([a1,a2]))

#Multiply 
print("\nMultiply")
print(a1.dot(a2))

#mean 
print("\nMEAN ")
print(np.mean(a1))

#mode 
print("\nMODE ")
print(np.mod(a1,a2))

#median 
print("\nMEDIAN ")
print(np.median(a2))

#array_split 
print("\nSplitting array into 2")
print(np.array_split(a1,2))

#std 
print("\nStandard Daviation : ")
print(np.std(a1))

#printing from a specific index
print("Printing from a specific index (here 2)")
x = np.where(a1 == 2)
print(x)

#Sorting 
print("Sorting the array ")
print(np.sort(a2))

#Add
print("Adding by using add() function : ")
print(np.add(a1,a2))

#subtract
print("Subtracting by using subtract() function : ")
print(np.subtract(a1,a2))

#Division
print("Dividing by using divide() function : ")
print(np.divide(a1,a2))

#Power
print("Squaring by using power() function : ")
print(np.power(a2,2))

#Multiple
print("Multiplying by using multiply() function : ")
print(np.multiply(a1,a2))

#ravel()
print(a1.ravel())

#resize
print(a1.resize(8))