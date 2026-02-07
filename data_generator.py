import pandas as pd
import numpy as np

np.random.seed(42)

n = 1000

data = pd.DataFrame({
    'demand': np.random.randint(50, 500, n),
    'supply': np.random.randint(50, 500, n),
    'hour': np.random.randint(0, 24, n),
    'base_price': np.random.uniform(5, 20, n)
})


data['surge_multiplier'] = 1 + (data['demand'] / data['supply']) * 0.5
data['final_price'] = data['base_price'] * data['surge_multiplier']

data.to_csv("dynamic_pricing_data.csv", index=False)

print("Dataset generated successfully!")
