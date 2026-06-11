# Retail Demand Forecasting with Machine Learning

---

## Project Overview

This project aims to forecast retail product demand using historical sales data and machine learning techniques. Accurate demand forecasting can help retailers optimize inventory planning, reduce stock shortages, and support operational decision-making.

---

## Business Problem

Retail businesses often face challenges in balancing product availability and inventory costs. Underestimating demand can lead to stockouts and lost sales, while overestimating demand can increase storage expenses.

The objective of this project is to build a machine learning model capable of predicting future product demand based on historical sales and operational factors.

---

## Dataset

The dataset contains information related to:

- Product sales
- Inventory levels
- Product pricing
- Discounts and promotions
- Seasonality
- Weather conditions
- Regional information

**Target Variable:** Units Sold

---

## Project Workflow

1. Data Preparation
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Feature Engineering
5. Feature Scaling
6. Model Development
7. Model Evaluation
8. Feature Importance Analysis

---

## Models Evaluated

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

---

## Results

Linear Regression achieved the best generalization performance among the evaluated models.

| Model                   | Test R² |
| ----------------------- | ------- |
| Linear Regression       | 0.341   |
| Decision Tree Regressor | 0.338   |
| Random Forest Regressor | 0.336   |

---

## Key Findings

- Inventory Level was identified as the most influential feature.
- Demand patterns varied across different months.
- Increasing model complexity did not significantly improve predictive performance.
- Inventory management appears to play a critical role in retail sales performance.

---

## Medium Article

Full project explanation:

https://medium.com/@chalimasadiah_21544/retail-demand-forecasting-with-machine-learning-8f90d56be060?postPublishedType=repub

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn

---

## Author

Chalima Sadiah
