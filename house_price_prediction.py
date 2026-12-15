
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load dataset
df = pd.read_csv("house_price_data.csv")

# 2. Separate features and target
X = df[["House_Size", "Bedrooms", "Property_Age"]]
y = df["Price"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Make predictions
predictions = model.predict(X_test)

# 6. Evaluate model
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, predictions)

# 7. Display results
print("HOUSE PRICE PREDICTION MODEL")
print("----------------------------")

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

print("\nActual vs Predicted Prices:")

results = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": predictions
})

print(results.round(2))

print("\nMODEL EVALUATION")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 3))

# 8. Batch Prediction - Multiple Houses

new_houses = pd.DataFrame({
    "House_Size": [2000, 1500, 2500],
    "Bedrooms": [4, 3, 5],
    "Property_Age": [2, 5, 1]
})

# Generate predictions
predictions = model.predict(new_houses)

# Add predictions to the dataset
new_houses["Predicted_Price"] = predictions

# Display results
print("\nBATCH HOUSE PRICE PREDICTION")
print("----------------------------")

print(new_houses.round(2).to_string(index=False))

# 9. Export predictions to CSV

new_houses.to_csv(
    "house_price_predictions.csv",
    index=False
)

print("\nPredictions exported successfully!")
print("File: house_price_predictions.csv")

