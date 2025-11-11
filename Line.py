import matplotlib.pyplot as plt
import numpy as np
xpoints = np.array([1, 8])
ypoints = np.array([3, 10])

x1points = np.array([1.1, 7.9])
y1points = np.array([3.1,9.9])


plt.plot(xpoints, ypoints, '*')
plt.plot(x1points, y1points)

plt.show()