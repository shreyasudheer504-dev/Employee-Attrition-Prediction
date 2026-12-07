# Machine Learning Models – Employee Attrition Prediction

## 1. Overview

This folder contains the trained machine learning models and supporting preprocessing files used in the Employee Attrition Prediction System.

These files are essential components of the application's prediction pipeline. They store trained classification models and categorical encoding information required to process employee data and generate attrition predictions.

The application uses these saved files to perform predictions without requiring model training every time the Streamlit application is executed.

## 2. Model Files Structure

```text
models/
│
├── attrition_encoders.pkl
├── attrition_models.pkl
├── classical_models.pkl
└── xgboost_model.json
```

## 3. Detailed File Description

### 3.1 attrition_encoders.pkl

**Purpose:** Stores the encoding objects used to transform categorical employee attributes into numerical representations.

Machine learning algorithms generally require numerical input. Therefore, categorical employee information must be converted into numerical values before it can be processed by the models.

**Main responsibilities:**
- Stores categorical encoding information.
- Supports consistent transformation of categorical features.
- Helps maintain the same encoding scheme during prediction.
- Supports preprocessing of employee input data.

### 3.2 attrition_models.pkl

**Purpose:** Stores trained machine learning model objects used in the employee attrition prediction workflow.

This file contains saved model objects that can be loaded into Python for prediction.

**Main responsibilities:**
- Stores trained model objects.
- Supports model loading and reuse.
- Enables employee attrition classification.
- Avoids unnecessary retraining during application execution.

### 3.3 classical_models.pkl

**Purpose:** Stores the trained classical machine learning models used for comparative attrition prediction.

This file contains the following models:

**Decision Tree Classifier**
- Uses decision rules to classify employee records.
- Builds a tree-like structure based on input features.
- Provides an interpretable classification approach.

**Random Forest Classifier**
- Combines multiple decision trees.
- Uses ensemble learning to generate predictions.
- Helps capture different patterns in employee data.

**Main responsibilities:**
- Stores the trained Decision Tree and Random Forest models.
- Supports loading both models into the Streamlit application.
- Enables comparison of predictions from different algorithms.

### 3.4 xgboost_model.json

**Purpose:** Stores the trained XGBoost classification model.

XGBoost is an optimized gradient boosting algorithm that builds an ensemble of decision trees sequentially to improve predictive performance.

**Main responsibilities:**
- Stores the trained XGBoost model.
- Supports loading the model using the XGBoost library.
- Generates employee attrition predictions.
- Provides prediction probabilities for the classification task.
- Supports comparison with other trained models.

## 4. Machine Learning Algorithms

The project uses three classification algorithms in its main comparative prediction workflow.

| Algorithm | Learning Approach | Purpose |
|---|---|---|
| Decision Tree | Tree-based learning | Employee attrition classification |
| Random Forest | Ensemble learning | Classification using multiple decision trees |
| XGBoost | Gradient boosting | Optimized ensemble classification |

The additional model files provide saved preprocessing information and model objects used in the broader prediction workflow.

## 5. Role of Model Files in the Application

The saved files support the following workflow:

1. The Streamlit application starts.
2. Saved preprocessing objects and trained models are loaded.
3. Employee details are collected through the prediction form.
4. Categorical input values are converted into numerical representations where required.
5. Input features are arranged in the required format.
6. The trained models process the employee information.
7. Predictions and probabilities are generated.
8. Results are displayed through the application dashboard.

## 6. Why Save Trained Models?

Saving trained models provides several advantages:

- **Reusability:** Models can be reused without training again.
- **Efficiency:** Reduces application startup work associated with model training.
- **Consistency:** Uses previously trained model parameters for predictions.
- **Deployment:** Makes it easier to integrate trained models into a web application.
- **Maintainability:** Separates model training from application execution.

## 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Model development and execution |
| Scikit-learn | Decision Tree and Random Forest |
| XGBoost | Gradient boosting classification |
| Pickle | Saving and loading Python objects |
| JSON | XGBoost model storage |

## 8. Important Notes

- The `.pkl` files should be loaded only from trusted sources because Python Pickle files can execute code during deserialization.
- The preprocessing objects must match the encoding scheme used during model training.
- The input features must follow the same order and representation expected by the trained models.
- The model files should not be renamed without updating their corresponding loading paths in the application.
- The saved model files are intended for use with the Employee Attrition Prediction application.

## 9. Folder Structure

```text
models/
│
├── README.md
├── attrition_encoders.pkl
├── attrition_models.pkl
├── classical_models.pkl
└── xgboost_model.json
```

## 10. Conclusion

The models folder contains the trained machine learning artifacts and preprocessing resources required by the Employee Attrition Prediction System.

Together, these files support categorical data transformation, model loading, employee attrition classification, and prediction generation within the Streamlit application.
