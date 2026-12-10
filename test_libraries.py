import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# NumPy
numbers = np.array([10, 20, 30, 40, 50])
print("NumPy:", numbers.mean())

# Pandas
data = pd.DataFrame({"Marks": [85, 90, 95]})
print("\nPandas:")
print(data)

# Matplotlib
plt.plot(numbers)
plt.title("My First Python Graph")
plt.show()