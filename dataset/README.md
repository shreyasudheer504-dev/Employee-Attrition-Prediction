# Employee Attrition Dataset

## 1. Overview

This folder contains the IBM HR Analytics Employee Attrition dataset used in the Employee Attrition Prediction project.

The dataset provides employee-related information, including personal details, job characteristics, compensation, job satisfaction, work environment, and employment history.

It serves as the primary data source for workforce analysis, exploratory data analysis, and machine learning-based employee attrition prediction.

## 2. Dataset Information

| Dataset Property | Details |
|---|---|
| Dataset Name | IBM HR Analytics Employee Attrition |
| File Name | `WA_Fn-UseC_-HR-Employee-Attrition.csv` |
| File Format | CSV (Comma-Separated Values) |
| Total Records | 1,470 |
| Total Attributes | 35 |
| Target Variable | `Attrition` |
| Learning Type | Supervised Machine Learning |
| Problem Type | Binary Classification |

## 3. Dataset Structure

The dataset contains 35 columns representing different aspects of employee information.

### A. Personal Information
- **Age:** Employee's age.
- **Gender:** Employee's gender.
- **MaritalStatus:** Employee's marital status.
- **Education:** Education level.
- **EducationField:** Employee's field of education.

### B. Employment Information
- **Department:** Department in which the employee works.
- **JobRole:** Employee's job position.
- **JobLevel:** Employee's job level.
- **BusinessTravel:** Frequency of business travel.
- **TotalWorkingYears:** Total professional working experience.
- **YearsAtCompany:** Number of years spent in the organization.
- **YearsInCurrentRole:** Number of years in the current job role.
- **YearsWithCurrManager:** Number of years working with the current manager.
- **YearsSinceLastPromotion:** Years since the last promotion.
- **NumCompaniesWorked:** Number of organizations previously worked for.

### C. Job Satisfaction and Work Environment
- **JobSatisfaction:** Employee's satisfaction with their job.
- **EnvironmentSatisfaction:** Satisfaction with the working environment.
- **RelationshipSatisfaction:** Satisfaction with workplace relationships.
- **WorkLifeBalance:** Employee's work-life balance rating.
- **JobInvolvement:** Level of involvement in work.
- **OverTime:** Whether the employee works overtime.

### D. Compensation and Performance
- **DailyRate:** Employee's daily rate.
- **HourlyRate:** Employee's hourly rate.
- **MonthlyIncome:** Employee's monthly income.
- **MonthlyRate:** Employee's monthly rate.
- **PercentSalaryHike:** Percentage increase in salary.
- **PerformanceRating:** Employee's performance rating.
- **StockOptionLevel:** Employee's stock option level.

### E. Additional Employee Attributes
- **DistanceFromHome:** Distance between home and workplace.
- **Education:** Employee's education level.
- **TrainingTimesLastYear:** Number of training sessions attended in the previous year.
- **YearsSinceLastPromotion:** Time elapsed since the last promotion.

The dataset also includes additional organizational and employee-related attributes used during analysis and prediction.

## 4. Target Variable – Attrition

The target variable is `Attrition`.

It represents whether an employee has left the organization.

| Value | Meaning |
|---|---|
| Yes | Employee has left the organization. |
| No | Employee has stayed in the organization. |

This target variable is used to train and evaluate the classification models.

The prediction task is to classify employee records into two categories: `Yes` or `No`.

## 5. Dataset Usage in the Project

The dataset is used in multiple parts of the application.

**Exploratory Data Analysis**
- Understanding the distribution of employee attributes.
- Examining relationships between employee characteristics.
- Identifying workforce patterns.

**Workforce Analytics**
- Department-wise attrition analysis.
- Age distribution analysis.
- Overtime and attrition comparison.
- Job satisfaction analysis.

**Machine Learning**
- Preparing input features and target labels.
- Training Decision Tree, Random Forest, and XGBoost classifiers.
- Evaluating classification performance.

**Employee Attrition Prediction**
- Providing reference values for missing-input handling.
- Supporting the processing and interpretation of employee information entered through the application.

## 6. Data Preprocessing

Before using the dataset for machine learning, employee attributes are prepared for model training.

The preprocessing workflow includes:

1. Loading the CSV dataset using Pandas.
2. Separating input features and the target variable.
3. Converting categorical variables into numerical representations.
4. Preparing the feature matrix for model training.
5. Splitting the dataset into training and testing subsets.
6. Using the prepared data to train the classification models.

The project uses a stratified 80:20 train-test split to preserve the target-class proportions across both subsets.

## 7. Dataset Characteristics

The dataset contains both numerical and categorical attributes.

**Numerical Attributes:** Age, MonthlyIncome, DailyRate, TotalWorkingYears, YearsAtCompany, and other numerical employee measurements.

**Categorical Attributes:** Gender, Department, JobRole, BusinessTravel, EducationField, MaritalStatus, and OverTime.

The dataset also contains an imbalanced target distribution, meaning the number of employees who stayed is greater than the number who left.

This imbalance is an important consideration when evaluating machine learning models, particularly recall and F1-score.

## 8. Dataset Source and Acknowledgement

The project uses the IBM HR Analytics Employee Attrition dataset, a commonly used sample dataset for studying employee turnover and workforce analytics.

The dataset is included for educational, analytical, and machine learning project purposes.

## 9. Folder Structure

```text
dataset/
│
├── README.md
│
└── WA_Fn-UseC_-HR-Employee-Attrition.csv
```

## 10. Conclusion

The IBM HR Analytics dataset forms the foundation of the Employee Attrition Prediction System.

Its employee-related attributes support workforce analysis, pattern identification, and supervised machine learning classification.

By using this dataset, the project demonstrates how structured HR data can be explored and applied to employee attrition prediction.
