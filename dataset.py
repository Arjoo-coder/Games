import numpy as np

data = np.genfromtxt("data.csv", delimiter=",", dtype=str, skip_header=1)

print("Imported Dataset:\n", data)

# Accessing specific col
names = data[:, 0]   # 1st
age = data[:, 1]     # 2nd
marks = data[:, 2]   # 3rd

print("\nNames:", names)
print("Age:", age)   
print("Marks:", marks)
