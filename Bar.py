import matplotlib.pyplot as plt

students = ['Alice', 'Bob', 'Charlie', 'David', 'Eva']
scores = [85, 90, 78, 88, 95]

plt.bar(students, scores, color='skyblue')
plt.xlabel('Students')
plt.ylabel('Scores')
plt.title('Student Scores')
plt.show()
