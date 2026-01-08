# CDC_project-23112082-

# AutoJudge: Problem Difficulty Classification & Score Prediction

## Project Overview

AutoJudge is an end-to-end Machine Learning project that automates the evaluation of problems by:
- Classifying problems into **Easy, Medium, and Hard**
- Predicting a **numerical score** based on problem features

The project follows a complete ML pipeline including data preprocessing, feature engineering, model training, evaluation, and deployment through a web interface built using **Streamlit**.

This system reduces manual bias and provides a scalable automated judging mechanism for educational and competitive platforms.

---

## Dataset Used

- **Dataset Type:** Tabular dataset (CSV format)
- **Used In:** `Autojudge.ipynb`
- **Description:**
  - Input features representing problem attributes
  - Target variables:
    - `difficulty_label` → Easy / Medium / Hard (Classification)
    - `score` → Numerical value (Regression)

### Dataset Split
- Training Data: 80%
- Testing Data: 20%
- Fixed random state for reproducibility

---

## Approach and Models Used

The project consists of two machine learning tasks:

### 1. Classification Task
Predicts the difficulty level of a problem.

**Models Used:**
- Logistic Regression (baseline)
- Linear Regression (final model)

**Reason for Selection:**
Random Forest performed better due to its ability to handle non-linear data and reduce overfitting.

---

### 2. Regression Task
Predicts the numerical score of a problem.

**Models Used:**
- Linear Regression (baseline)
- Random Forest Regressor (final model)

**Reason for Selection:**
Random Forest Regressor captures complex relationships between features and improves prediction accuracy.

---

## Evaluation Metrics

Models were evaluated on unseen test data.

### Classification Metrics
- Accuracy 52%
- Confusion Matrix
- Actual Predicted
        Easy Medium Hard
Easy    31   60     45
Medium  6    313    106
Hard    17   160    85


### Regression Metrics
- MAE (Mean Absolute Error) 3.06
- RMSE (Root Mean Squared Error) 3.83

All reported results correspond exactly to the submitted code and experiments.

---

## Steps to Run the Project Locally

### 1. Clone the Repository
### 2. Install Dependencies
### 3. Run the Jupyter Notebook
### 4. Run the Web Application
streamlit run app_new.py

## Features

User-friendly input fields
Real-time prediction
Displays:
  Predicted Difficulty Level
  Predicted Score

## 🎥 Demo Video
Google Drive link:  
https://drive.google.com/drive/folders/1JRz-t20Do234D5DINXjgfw2OsL71E_fL
