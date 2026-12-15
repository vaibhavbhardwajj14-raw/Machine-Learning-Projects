# House Price Prediction Using Machine Learning

## Project Overview
This project uses Multiple Linear Regression to predict house prices based on property characteristics.

The model is trained using historical housing data and generates price estimates for new properties.

## Business Problem
Real estate companies need an efficient way to estimate property prices using information such as house size, number of bedrooms, and property age.

## Objectives
- Build a supervised Machine Learning regression model.
- Predict house prices using multiple features.
- Evaluate model performance.
- Generate predictions for new properties.
- Perform batch predictions for multiple houses.
- Export prediction results into CSV files.

## Dataset Description
The dataset contains 25 illustrative housing records and four columns.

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
**Input Features:**
- House_Size
- Bedrooms
- Property_Age

**Target Variable:** Price

## Project Screenshots

### Model Evaluation
![Model Evaluation](model_evaluation.png)

### Batch Prediction Results
![Batch Predictions](batch_predictions.png)

## Model Evaluation Results


The model was evaluated using the test dataset.

| Evaluation Metric | Result |
|---|---:|
| MAE | 1.45 |
| MSE | 2.63 |
| RMSE | 1.62 |
| R² Score | 0.987 |

**Interpretation:**
- MAE of 1.45 lakh represents the average absolute prediction error.
- RMSE of 1.62 lakh measures prediction error in the original price unit.
- R² of 0.987 indicates that the model explains approximately 98.7% of the variation in test-set prices.

These results are based on a small illustrative dataset and should not be interpreted as proof of real-world pricing accuracy.

## Batch Prediction Results

The trained model generated predictions for three new properties.

| House Size (sqft) | Bedrooms | Property Age | Predicted Price (Lakh) |
|---:|---:|---:|---:|
| 2000 | 4 | 2 | 81.44 |
| 1500 | 3 | 5 | 60.43 |
| 2500 | 5 | 1 | 103.46 |

## Project Outputs
- `house_price_data.csv` – Original housing dataset.
- `house_price_predictions.csv` – Predicted prices for new houses.
- `house_price_prediction.py` – Complete Python implementation.

## Limitations
- The project uses a small illustrative dataset of 25 records.
- The data does not represent actual real estate transactions.
- Model performance may differ significantly on larger real-world datasets.
- Predictions should not be treated as reliable market valuations.

## Future Improvements
- Use a larger real-world housing dataset.
- Compare additional regression algorithms.
- Improve performance through feature engineering.
- Develop an interactive house price prediction interface.

## Author
Machine Learning Portfolio Project – Data Analytics Learning Journey
