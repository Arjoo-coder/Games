import numpy as np

arr = np.array([[1, 2, 3, 4, 5],
                [4, 5, 6, 7, 8],
                [7, 8, 9, 5, 7],
                [3, 5, 3, 2, 6],
                [5, 7, 3, 2 ,5]])

print("Original Array:\n", arr)

# Swap col 0 and col 2
arr[:, [0, 2]] = arr[:, [2, 0]]

print("\nArray After Swapping Column 0 and 2:\n", arr)
