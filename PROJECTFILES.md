# Project File – Employee Attrition Prediction System

## 1. Introduction

The Employee Attrition Prediction System is a machine learning-based web application developed using Python and Streamlit. It analyzes employee information, identifies workforce trends, and predicts the possibility of employee attrition using three trained classification models.

The project follows a modular structure in which the dataset, trained models, and application interface work together to generate analytical insights and predictions.

## 2. Internal Project Structure

```text
employee-attrition-prediction/
│
├── app.py
│
├── WA_Fn-UseC_-HR-Employee-Attrition.csv
│
├── classical_models.pkl
│
├── xgboost_model.json
│
├── requirements.txt
│
├── README.md
│
└── PROJECT_FILE.md
```

### File Description

| File | Purpose |
|---|---|
| `app.py` | Main Streamlit application containing dashboard pages, data processing, and prediction logic. |
| `WA_Fn-UseC_-HR-Employee-Attrition.csv` | Employee dataset used for workforce analysis and prediction inputs. |
| `classical_models.pkl` | Stores the trained Decision Tree and Random Forest models. |
| `xgboost_model.json` | Stores the trained XGBoost classification model. |
| `requirements.txt` | Lists the Python libraries required to execute the application. |
| `README.md` | Provides the project overview, features, technologies, and setup instructions. |
| `PROJECT_FILE.md` | Explains the internal project structure and application workflow. |

## 3. Dataset Structure

The application uses the IBM HR Analytics Employee Attrition dataset.

**Dataset specifications:**
- Total records: 1,470
- Total columns: 35
- Target column: `Attrition`
- Learning approach: Supervised Learning
- Problem type: Binary Classification

### Important Dataset Attributes

**Personal Information**
- Age
- Gender
- MaritalStatus
- Education
- EducationField

**Professional Information**
- Department
- JobRole
- JobLevel
- BusinessTravel
- TotalWorkingYears
- YearsAtCompany
- YearsInCurrentRole
- YearsWithCurrManager

**Employee Satisfaction and Work Environment**
- JobSatisfaction
- EnvironmentSatisfaction
- RelationshipSatisfaction
- WorkLifeBalance
- JobInvolvement
- OverTime

**Compensation and Performance**
- MonthlyIncome
- MonthlyRate
- DailyRate
- HourlyRate
- PercentSalaryHike
- PerformanceRating

The `Attrition` column represents the target variable, indicating whether an employee has left the organization (`Yes`) or stayed (`No`).

## 4. Main Application – app.py

The `app.py` file is the core component of the project. It connects the dataset, trained machine learning models, analytical functions, and Streamlit interface.

### Main Responsibilities

- Configures the Streamlit application.
- Loads the employee dataset.
- Loads the previously trained machine learning models.
- Processes employee information.
- Generates workforce analytics.
- Accepts employee details through interactive input forms.
- Generates attrition predictions and probabilities.
- Displays model performance comparisons.
- Presents results through charts, tables, and dashboard components.

### Application Navigation

The application contains five main sections.

#### 4.1 Executive Overview

Provides a high-level summary of the workforce.

Main functions:
- Displays employee-related key performance indicators.
- Summarizes workforce distribution.
- Presents overall attrition information.
- Provides an initial understanding of organizational workforce patterns.

#### 4.2 Workforce Insights

Focuses on detailed employee data analysis.

Main analytical components:

**Department-wise Attrition Analysis**
- Examines attrition across different departments.
- Helps compare workforce patterns between departments.

**Employee Age Analysis**
- Displays employee age distribution.
- Helps understand workforce composition.

**Overtime Analysis**
- Examines the relationship between overtime and employee attrition.
- Compares attrition patterns among employees working overtime and those who do not.

**Job Satisfaction Analysis**
- Examines employee satisfaction levels.
- Helps identify patterns between job satisfaction and attrition.

**Key Workforce Observations**
- Summarizes important findings from the analytical visualizations.

#### 4.3 Attrition Prediction

This section provides interactive employee-level predictions.

**Workflow:**

1. The user enters employee-related information through the Streamlit form.
2. The application validates the entered values.
3. Missing inputs are handled using available dataset statistics.
4. Categorical variables are converted into numerical representations using the application's category mappings.
5. The processed employee information is arranged in the required feature order.
6. The input is passed to the three trained models.
7. Each model generates an attrition prediction and probability.
8. The results are displayed for comparison.

**Prediction Models:**
- Decision Tree
- Random Forest
- XGBoost

The section also provides a comparison of model outputs and an overall prediction interpretation.

#### 4.4 Model Intelligence

This section evaluates and compares the three machine learning models.

Evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-Score

It also displays confusion matrices to help understand correct and incorrect classifications.

The purpose of this section is to compare model performance rather than rely on accuracy alone.

#### 4.5 Project Information

Provides information about the project, its purpose, technologies, and machine learning approach.

## 5. Machine Learning Model Files

### 5.1 classical_models.pkl

This file stores two trained classification models:

- Decision Tree Classifier
- Random Forest Classifier

The models are loaded into the Streamlit application using Python's Pickle library.

### 5.2 xgboost_model.json

This file stores the trained XGBoost classification model.

It is loaded using the XGBoost model-loading functionality.

Both model files allow the application to perform predictions without retraining the models every time the application starts.

## 6. Application Architecture

The project follows a client-server-style application structure with integrated machine learning components.

### Main Components

**1. User Interface Layer**
- Developed using Streamlit.
- Provides navigation, input forms, charts, tables, and prediction results.

**2. Data Layer**
- Uses the IBM HR Analytics CSV dataset.
- Supplies employee information for analysis and input preprocessing.

**3. Processing Layer**
- Handles data loading and input validation.
- Performs missing-value handling and categorical encoding.
- Prepares the feature input required by the models.

**4. Machine Learning Layer**
- Contains Decision Tree, Random Forest, and XGBoost.
- Generates employee attrition predictions and probabilities.

**5. Visualization Layer**
- Displays workforce statistics and analytical charts.
- Presents model evaluation results and prediction comparisons.

### System Workflow

```text
          User
           |
           v
    Streamlit Interface
           |
           v
      app.py
           |
     +-----+------+
     |            |
     v            v
  Dataset     User Input
     |            |
     +-----+------+
           |
           v
    Data Processing
           |
           v
    Feature Preparation
           |
           v
   Machine Learning Models
           |
     +-----+------+
     |      |     |
     v      v     v
    DT      RF   XGBoost
     |      |     |
     +------+------+ 
            |
            v
     Prediction Results
            |
            v
     Dashboard Display
```

## 7. Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application development |
| Pandas | Dataset loading and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Decision Tree, Random Forest, and evaluation metrics |
| XGBoost | Gradient boosting classification |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Pickle | Storage and loading of classical ML models |

## 8. Execution Workflow

The application follows this execution sequence:

1. Streamlit initializes the application.
2. The employee dataset is loaded.
3. The trained classification models are loaded.
4. The user navigates through the dashboard.
5. Workforce analytics are generated from the dataset.
6. Employee details are collected when prediction is requested.
7. Input preprocessing is performed.
8. The trained models generate predictions.
9. Prediction results and analytical information are displayed.

## 9. Limitations

- The application uses a predefined sample HR dataset.
- Model performance is affected by class imbalance.
- Attrition prediction performance, particularly recall, requires further improvement.
- Predictions are based on patterns learned from the available dataset.
- The application does not connect to a live organizational HR database.

## 10. Future Scope

- Improve minority-class prediction performance.
- Integrate explainable AI techniques such as SHAP.
- Add more detailed workforce analytics.
- Explore cloud deployment.
- Integrate live HR data with suitable security and privacy controls.
- Improve prediction transparency and model evaluation.

## 11. Conclusion

The project integrates data analysis, machine learning, and interactive web application development into a single Employee Attrition Prediction System.

Its modular structure separates the dataset, trained models, processing logic, and user interface, making the application easier to understand, maintain, and extend.

The system demonstrates the practical application of machine learning in workforce analytics and provides an interactive environment for exploring employee attrition patterns.
