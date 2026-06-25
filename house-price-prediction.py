import pandas as pd
from sklearn.linear_model import LinearRegression

# Sample dataset
data = {
    'Area': [1000, 1500, 2000, 2500, 3000],
    'Bedrooms': [2, 3, 3, 4, 4],
    'Price': [3000000, 4500000, 6000000, 7500000, 9000000]
}

df = pd.DataFrame(data)

# Features and target
X = df[['Area', 'Bedrooms']]
y = df['Price']

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict
area = float(input("Enter Area (sq ft): "))
bedrooms = int(input("Enter Number of Bedrooms: "))

prediction = model.predict([[area, bedrooms]])

print(f"Predicted House Price: ₹{prediction[0]:,.2f}")