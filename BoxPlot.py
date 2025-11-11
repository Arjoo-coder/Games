import matplotlib.pyplot as plt

data = [12,15,17,9,10,18,22,13,70,14,75]

plt.boxplot(data)
plt.title("BOXPLOT")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()