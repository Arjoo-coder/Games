import matplotlib.pyplot as plt

# First subplot
plt.subplot(2,2,1)
plt.plot([1,2,3], [4,5,6])
plt.title("Line")

# Second subplot
plt.subplot(2,2,2)
plt.bar([1,2,3], [4,5,6])
plt.title("Bar")

# Third subplot
plt.subplot(2,2,3)
plt.scatter([1,2,3], [4,5,6])
plt.title("Scatter")

# Fourth subplot
plt.subplot(2,2,4)
plt.hist([1,2,2,3,3,3])
plt.title("Histogram")

plt.tight_layout()  # Plots ke labels overlap na ho
plt.show()
