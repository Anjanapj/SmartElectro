import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
data = pd.read_csv('used_phone.csv')

# Remove extra spaces from column names
data.columns = data.columns.str.strip()

print("Columns in dataset:")
print(data.columns.tolist())

# 🔥 Automatically detect price column
price_column = None

for col in data.columns:
    if "price" in col.lower():
        price_column = col
        break

if price_column is None:
    raise Exception("No price column found in dataset!")

print("Using price column:", price_column)

# Convert categorical columns
data = pd.get_dummies(data)

# Split features and target
X = data.drop(price_column, axis=1)
y = data[price_column]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
pickle.dump(model, open("mobile_price_model.pkl", "wb"))

print("✅ Model trained and saved successfully!")