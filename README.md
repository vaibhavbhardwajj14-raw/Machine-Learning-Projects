# House Price Prediction Using Machine Learning

## Project Overview
This project uses Machine Learning to predict house prices based on property characteristics.

A Multiple Linear Regression model is trained using historical housing data and predicts estimated prices for new properties.

## Business Problem
Real estate companies need an efficient way to estimate property prices using information such as house size, number of bedrooms, and property age.

## Objectives
- Build a supervised Machine Learning regression model.
- Predict house prices using multiple features.
- Evaluate model performance.
- Generate predictions for new houses.
- Export prediction results into CSV files.

## Dataset Description

The dataset contains 25 housing records and four columns.

| Column | Description |
|---|---|
| House_Size | Property size in square feet |
| Bedrooms | Number of bedrooms |
| Property_Age | Age of the property in years |
| Price | Actual house price in lakh |

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Multiple Linear Regression

## Machine Learning Workflow
1. Dataset creation and CSV export.
2. Data loading and inspection.
3. Feature and target separation.
4. Train-test splitting (80:20).
5. Multiple Linear Regression model training.
6. Price prediction on test data.
7. Model evaluation using MAE, MSE, RMSE and R².
8. Prediction of new houses.
9. Batch prediction for multiple houses.
10. Exporting predictions to CSV.

## Model Features
- House_Size
- Bedrooms
- Property_Age

**Target Variable:** Price

## Project Outputs
- `house_price_data.csv` – Original housing dataset.
- `house_price_predictions.csv` – Predicted prices for new houses.

## Limitations
- The project uses a small, illustrative dataset of 25 records.
- The dataset is not sourced from actual real estate transactions.
- Predictions should not be treated as reliable market valuations.

## Future Improvements
- Use a larger real-world housing dataset.
- Compare additional regression algorithms.
- Improve model performance through feature engineering.
- Develop an interactive prediction interface.

## Author
Machine Learning Portfolio Project – Data Analytics Learning Journey