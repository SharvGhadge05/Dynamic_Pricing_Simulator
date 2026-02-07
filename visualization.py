import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("dynamic_pricing_data.csv")

plt.scatter(data['demand'], data['final_price'])
plt.xlabel("Demand")
plt.ylabel("Final Price")
plt.title("Demand vs Dynamic Price")
plt.show()
