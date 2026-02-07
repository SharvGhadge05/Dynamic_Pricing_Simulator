import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Load data
data = pd.read_csv("dynamic_pricing_data.csv")

X = data[['demand', 'supply', 'hour', 'base_price']]
y = data['final_price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

print("Model Trained Successfully")
print("Mean Absolute Error:", mae)

# Revenue comparison simulation
original_revenue = (data['base_price'] * data['demand']).sum()
dynamic_revenue = (data['final_price'] * data['demand']).sum()

improvement = ((dynamic_revenue - original_revenue) / original_revenue) * 100

print("Revenue Improvement: {:.2f}%".format(improvement))
