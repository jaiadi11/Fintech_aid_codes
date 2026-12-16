
import numpy as np

prices = np.array([100, 105, 110, 98, 115, 120])

print("First price:", prices[0])
print("Last price:", prices[-1])
print("First three prices:", prices[:3])
print("Prices from index 2:", prices[2:])
print("Prices above 105:", prices[prices > 105])
