
import numpy as np

# Price changes and percentage returns
prices = np.array([100, 105, 110, 98, 115])

changes = np.diff(prices)
percentage_changes = (changes / prices[:-1]) * 100

print("Price changes:", changes)
print("Percentage changes:", percentage_changes)

# Weighted portfolio return
returns = np.array([0.08, 0.12, -0.04])
weights = np.array([0.40, 0.35, 0.25])

weighted_return = np.sum(returns * weights)

print("Portfolio return:", weighted_return * 100, "%")
print("Highest stock return:", np.max(returns) * 100, "%")
print("Highest return index:", np.argmax(returns))
