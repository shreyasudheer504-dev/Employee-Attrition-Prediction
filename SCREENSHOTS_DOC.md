# Employee Attrition Prediction Using Machine Learning

## People Intelligence – Workforce Analytics Platform

A Machine Learning-based web application designed to analyze employee attrition, understand workforce patterns, and predict employee retention using multiple classification algorithms.

---

## 1. Project Overview

Employee attrition is one of the major challenges faced by organizations. When employees leave an organization, it can affect productivity, recruitment costs, team performance, and overall business growth.

This project, **People Intelligence – Workforce Analytics Platform**, is developed to analyze employee information, identify patterns associated with employee attrition, and predict whether an employee is likely to stay or leave the organization.

The application combines workforce analytics, data visualization, and machine learning models to provide meaningful insights into employee behavior.

Three machine learning algorithms are implemented and compared:

- Decision Tree
- Random Forest
- XGBoost

The application provides an interactive interface where users can enter employee details and generate attrition predictions using the trained models.

## 2. Project Objectives

The main objectives of this project are:

- Analyze employee information and workforce distribution.
- Identify important factors associated with employee attrition.
- Understand attrition patterns across departments.
- Analyze the relationship between overtime and employee attrition.
- Examine employee age and job satisfaction patterns.
- Develop machine learning models to predict employee attrition.
- Compare the performance of different classification algorithms.
- Provide an interactive application for employee assessment.
- Support workforce analysis and data-driven organizational planning.

## 3. Dataset Description

**Dataset:** IBM HR Analytics Employee Attrition & Performance

**File:** `WA_Fn-UseC_-HR-Employee-Attrition.csv`

The dataset contains employee-related information, including demographic details, job characteristics, salary information, satisfaction levels, work experience, and attrition status.

### Dataset Information

| Attribute | Details |
|---|---|
| Total Records | 1,470 |
| Total Columns | 35 |
| Input Features | 34 |
| Target Variable | Attrition |
| Retained Employees | 1,233 |
| Departed Employees | 237 |
| Overall Attrition Rate | 16.12% |

The target variable is **Attrition**, which indicates whether an employee has left the organization.

- `Yes` – Employee has left the organization.
- `No` – Employee has remained in the organization.

## 4. Data Analysis and Workforce Insights

The dataset was analyzed to understand workforce distribution and identify patterns related to employee attrition.

### 4.1 Workforce Distribution

The dataset contains 1,470 employee records.

- 1,233 employees remained in the organization.
- 237 employees left the organization.
- The overall attrition rate is 16.12%.

This provides an initial understanding of employee retention within the organization.

### 4.2 Department-Wise Attrition Analysis

Department-wise analysis helps identify how employee attrition differs across organizational departments.

| Department | Total Employees | Departed Employees | Attrition Rate |
|---|---:|---:|---:|
| Human Resources | 63 | 12 | 19.05% |
| Research & Development | 961 | 133 | 13.84% |
| Sales | 446 | 92 | 20.63% |

The Sales department has the highest attrition rate among the three departments, followed by Human Resources.

### 4.3 Employee Age Analysis

Age-based analysis helps understand the distribution of employee attrition across different age groups.

The average age of employees who left the organization is approximately 34 years, while the average age of employees who stayed is approximately 38 years.

A considerable proportion of employee attrition is observed among employees in the age group of approximately 28–40 years.

### 4.4 Overtime and Employee Attrition

Overtime is an important factor examined during workforce analysis.

| Overtime | Total Employees | Departed Employees | Attrition Rate |
|---|---:|---:|---:|
| No | 1,054 | 110 | 10.44% |
| Yes | 416 | 127 | 30.53% |

The attrition rate among employees who work overtime is considerably higher than among employees who do not work overtime.

This indicates an association between overtime and employee attrition in the analyzed dataset. However, it does not establish that overtime alone causes employees to leave.

### 4.5 Job Satisfaction Analysis

Job satisfaction is another important factor considered in employee attrition analysis.

The dataset represents job satisfaction using four levels:

| Value | Satisfaction Level |
|---|---|
| 1 | Low |
| 2 | Medium |
| 3 | High |
| 4 | Very High |

Analyzing job satisfaction helps understand how employee satisfaction levels are distributed and how they relate to attrition.

### 4.6 Key Workforce Observations

The analysis highlights several important observations:

- The overall employee attrition rate is 16.12%.
- The Sales department has the highest attrition rate.
- Employees working overtime show a higher attrition rate.
- Employees who left the organization have a lower average age than employees who stayed.
- Job satisfaction is an important workforce attribute to examine.

These observations provide an analytical foundation for the machine learning prediction process.

## 5. Machine Learning Implementation

Three classification algorithms are implemented to predict employee attrition.

### 5.1 Decision Tree Classifier

Decision Tree is a supervised machine learning algorithm that makes predictions using a tree-like structure of decision rules.

It divides the dataset into smaller groups based on feature conditions and produces a final classification.

### 5.2 Random Forest Classifier

Random Forest is an ensemble learning algorithm that combines multiple decision trees to generate predictions.

It uses the predictions of several trees to produce a final classification result.

### 5.3 XGBoost Classifier

XGBoost (Extreme Gradient Boosting) is an ensemble machine learning algorithm based on gradient boosting.

It builds multiple decision trees sequentially, where each new tree attempts to improve the predictions made by the previous trees.

## 6. Model Training and Evaluation

The dataset is divided into training and testing sets using an 80:20 split.

A stratified splitting approach is used to maintain the distribution of the target classes across both sets.

The models are evaluated using the following performance metrics:

- **Accuracy:** Measures the proportion of total predictions that are correct.
- **Precision:** Measures how many predicted positive cases are actually positive.
- **Recall:** Measures how many actual positive cases are correctly identified.
- **F1-Score:** Represents the harmonic mean of precision and recall.

### 6.1 Model Performance Comparison

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Decision Tree | 36.73% | 14.36% | 59.57% | 23.14% |
| Random Forest | 82.65% | 33.33% | 8.51% | 13.56% |
| XGBoost | 86.05% | 68.75% | 23.40% | 34.92% |

### 6.2 Model Performance Interpretation

Based on the evaluated results:

- XGBoost achieves the highest accuracy of 86.05%.
- XGBoost also achieves the highest precision of 68.75%.
- XGBoost records the highest F1-score of 34.92%.
- Decision Tree achieves the highest recall of 59.57%.
- Random Forest achieves an accuracy of 82.65%.

Although XGBoost performs best in accuracy, precision, and F1-score, Decision Tree identifies a larger proportion of actual attrition cases based on recall.

Recall is particularly important in employee attrition prediction because failing to identify employees who may leave can result in missed opportunities for retention planning.

The relatively low recall values of Random Forest and XGBoost also indicate that further model improvement may be necessary, particularly because the dataset contains fewer attrition cases than non-attrition cases.

## 7. Application Screenshots and Detailed Explanation

The following 17 screenshots demonstrate the different sections, analytical modules, and functionalities of the developed People Intelligence application.

### 7.1 Executive Overview Dashboard

**Figure 1: Executive Overview – People Intelligence Platform**

The Executive Overview is the main landing page of the application. It provides a centralized summary of employee attrition and workforce statistics.

The page introduces the platform through the heading Understanding Employee Attrition and explains its purpose of combining workforce statistics, predictive modelling, and machine learning evaluation.
Key Workforce Statistics
The dashboard displays four important indicators:
Metric	Value	Description
Total Workforce	1,470	Total employee records in the dataset.
Employees Retained	1,233	Employees who stayed with the organization.
Employees Departed	237	Employees recorded as having left.
Attrition Rate	16.1%	Percentage of employees who left.The attrition rate is calculated using:

Attrition Rate = (Employees Departed / Total Employees) × 100

Therefore:

(237 / 1470) × 100 = 16.12%

Workforce Distribution
A bar chart represents the distribution of retained and departed employees.

It provides a quick comparison between employees who stayed and employees who left the organization.
Analytical Summary
The dashboard also displays important dataset information:
- Dataset: IBM HR Analytics Employee Attrition.
- Dataset dimensions: 1,470 records and 35 features.
- Prediction target: Attrition (Yes / No).
- Learning approach: Supervised Machine Learning.
Purpose: This section provides an immediate understanding of the dataset and the overall workforce distribution before users explore more detailed analytical modules.

![Figure 1 – Executive Overview](screenshots/s1.png)

### 7.2 Workforce Distribution and Analytical Summary

Figure 2: Workforce Distribution and Dataset Summary

This section presents a graphical comparison of employee retention and employee attrition.

The workforce distribution chart highlights the difference between the two employee categories.
- Departed employees: 237
- Retained employees: 1,233
The analytical summary panel provides information about the dataset, its dimensions, the prediction target, and the supervised learning approach.

This visualization helps users understand the class distribution of the dataset, which is particularly important when developing classification models.

Since the number of retained employees is considerably higher than the number of departed employees, the dataset exhibits class imbalance.

This imbalance is an important consideration during model training and evaluation.

![Figure 2 – Workforce Distribution](screenshots/s2.png)

### 7.3 Analytical Modules

**Figure 3: Workforce Analytical Modules**

The application provides three major analytical entry points.
Workforce Insights
This module explores employee demographics, departmental distribution, workforce composition, and attrition patterns through graphical visualizations.
Predictive Analytics
This module accepts employee information and uses trained machine learning classification models to assess employee attrition.
Model Intelligence
This module compares the performance of the implemented machine learning algorithms using appropriate evaluation metrics.

These modules divide the application into descriptive analytics, predictive analytics, and model evaluation.

This organization makes the application easier to navigate and provides a structured analytical workflow.
These modules help users examine workforce characteristics, employee attrition patterns, and important organizational factors.

![Figure 3 – Analytical Modules](screenshots/s3.png)

### 7.4 Workforce Insights Module

The Workforce Insights module provides a detailed examination of the employee dataset.

It focuses on workforce composition, employee demographics, departmental attrition, overtime, and job satisfaction.

#### 7.4.1 Workforce Summary

**Figure 4: Workforce Summary Dashboard**

The Workforce Summary presents four major workforce indicators.
Indicator	Value
Total Employees	1,470
Employees Retained	1,233
Employees Departed	237
Attrition Rate	16.12%These values provide an overview of employee retention and attrition within the dataset.

The attrition rate represents the proportion of employees who left the organization relative to the total number of employees.

The summary acts as the starting point for understanding the detailed workforce analysis presented in the following sections.

![Figure 4 – Workforce Summary](screenshots/s4.png)

#### 7.4.2 Department-Wise Attrition Analysis

**Figure 5: Department-Wise Employee Attrition**

This section investigates how employee attrition is distributed across different organizational departments.

The dashboard provides two visualizations:
1. Employee Count by Department.
2. Attrition Rate by Department.
It also includes a detailed table showing total employees, departed employees, and department-wise attrition rates.
Department-wise Statistics
Department	Total Employees	Employees Departed	Attrition Rate
Human Resources	63	12	19.05%
Research & Development	961	133	13.84%
Sales	446	92	20.63%Analysis and Interpretation
Human Resources

The Human Resources department contains 63 employees, of whom 12 departed. Its observed attrition rate is 19.05%.

Research & Development

Research & Development has the largest workforce, with 961 employees. A total of 133 employees departed, resulting in an attrition rate of 13.84%.

Sales

The Sales department contains 446 employees, with 92 recorded departures. Its observed attrition rate is 20.63%.
Key Observation
The Sales department has the highest observed attrition rate among the three departments, at 20.63%.

Although Research & Development accounts for the largest number of departures, its attrition rate is comparatively lower.

This demonstrates why both employee counts and attrition percentages are important when examining workforce turnover.

![Figure 5 – Department-Wise Attrition](screenshots/s5.png)

#### 7.4.3 Employee Age Analysis

**Figure 6: Employee Age and Attrition Analysis**

This section examines employee age distribution and its relationship with attrition.

It helps users understand how employee age varies between employees who stayed and employees who left the organization.

![Figure 6 – Employee Age Analysis](screenshots/s6.png)

#### 7.4.4 Overtime Attrition Analysis

**Figure 7: Overtime and Employee Attrition**

This section investigates the relationship between overtime status and employee attrition.

The dashboard uses a stacked bar chart to compare retained and departed employees across two overtime categories:
- Overtime = No
- Overtime = Yes
Overtime-wise Statistics
Overtime	Total Employees	Employees Departed	Attrition Rate
No	1,054	110	10.44%
Yes	416	127	30.53%Analysis and Interpretation
Employees Without Overtime

Among the 1,054 employees who did not work overtime, 110 departed.

The observed attrition rate is 10.44%.

Employees With Overtime

Among the 416 employees who worked overtime, 127 departed.

The observed attrition rate is 30.53%.
Key Observation
Employees with overtime = Yes have a substantially higher observed attrition rate than employees with overtime = No.

The difference between the two rates is approximately 20.09 percentage points.

This makes overtime one of the important workforce characteristics to investigate further when studying employee attrition.

The relationship shown in this chart represents an association in the dataset and does not establish that overtime directly causes employees to leave.

![Figure 7 – Overtime Analysis](screenshots/s7.png)

#### 7.4.5 Job Satisfaction Analysis

**Figure 8: Job Satisfaction and Workforce Analysis**

The Job Satisfaction Analysis examines the distribution of retained and departed employees across four satisfaction levels.

The dataset uses the following job satisfaction scale:
Level	Description
Level 1	Low
Level 2	Medium
Level 3	High
Level 4	Very HighThe visualization uses a stacked bar chart to compare employee retention and attrition at each satisfaction level.
Analytical Purpose
This analysis helps explore:
- How employee attrition is distributed across satisfaction levels.
- The number of retained employees at each satisfaction level.
- The number of departed employees at each satisfaction level.
- Whether lower satisfaction categories show different attrition patterns compared with higher satisfaction categories.
Job satisfaction is an important variable to examine in workforce analytics because it provides information about employees' reported satisfaction with their jobs.

The visualization supports descriptive analysis of satisfaction and attrition without assuming a direct causal relationship.

![Figure 8 – Job Satisfaction Analysis](screenshots/s8.png)

#### 7.4.6 Key Workforce Observations

**Figure 9: Important Workforce Insights**

TAfter presenting the workforce visualizations, the application highlights important observations derived from the dataset.

The dashboard identifies two major findings:

Observation 1: Department-wise Attrition

The Sales department has the highest observed attrition rate, at 20.63%.

Observation 2: Overtime and Attrition

Employees with overtime = Yes have a higher observed attrition rate of 30.53%.

The application also clarifies that these findings represent descriptive statistics from the IBM HR Analytics dataset.

They indicate associations between workforce characteristics and employee attrition rather than proof of causation.

This section converts the numerical analysis into understandable workforce observations.

![Figure 9 – Workforce Observations](screenshots/s9.png)

### 7.5 Employee Attrition Prediction Module

### 7.5.1 Employee Assessment Overview

**Figure 10: Employee Assessment Interface**

The Employee Attrition Prediction module is the predictive component of the application.

It allows users to enter employee-related information through an interactive assessment form.

The application uses the supplied employee details as input to the trained machine learning classification models.
Employee Information Input
The displayed assessment form includes fields such as:
Feature	Description
Age	Employee's age.
DailyRate	Employee's daily rate.
DistanceFromHome	Distance between the employee's home and workplace.
EducationField	Employee's educational field.
Gender	Employee gender category.
BusinessTravel	Employee business travel frequency.
Department	Department in which the employee works.
Education	Employee education level.
EnvironmentSatisfaction	Employee's reported environment satisfaction level.
HourlyRate	Employee hourly rate.The interface allows users to enter available employee information.

Unknown numerical fields can be left blank, while categorical fields can use the Not Provided option where supported by the application.
Prediction Process
The employee assessment follows a machine learning prediction workflow:
1. The user enters the available employee information.
2. The application processes the supplied employee attributes.
3. The input data is prepared in the format required by the trained models.
4. The trained classification algorithms process the employee information.
5. The system generates an attrition classification.
6. The model predictions and probabilities are presented through the application.
Machine Learning Algorithms Used
The prediction system integrates three classification algorithms:

Decision Tree Classifier

A Decision Tree uses a sequence of decision rules to classify employees into attrition categories.

It provides a tree-based approach to understanding relationships between employee attributes and the prediction target.

Random Forest Classifier

Random Forest combines multiple decision trees to produce an ensemble prediction.

It uses the collective output of multiple trees to improve classification performance.

XGBoost Classifier

XGBoost is an ensemble learning algorithm based on gradient boosting.

It builds decision trees sequentially, with each new tree contributing to the improvement of the overall predictive model.
Prediction Target
The target variable is:

Attrition

It contains two possible categories:
- Yes – Employee departed.
- No – Employee retained.
The objective is to classify the employee into one of these two categories based on the information supplied to the model.

The system is designed to support workforce analysis and should not be treated as a definitive assessment of an individual's future employment decision.

![Figure 9 – Employee Assessment Interface](screenshots/s10.png)

### 7.6 Employee Attrition Prediction – Input Interface

**Figure 11: Employee Information Input Form**

This section provides an interactive input form where users can enter employee details to generate an attrition prediction.

The form includes several employee-related attributes, such as:

- Job Involvement
- Job Level
- Job Role
- Job Satisfaction
- Marital Status
- Monthly Income
- Monthly Rate
- Number of Companies Worked
- Overtime
- Percent Salary Hike
- Performance Rating
- Relationship Satisfaction
- Stock Option Level
- Total Working Years
- Training Times Last Year
- Work-Life Balance
- Years at Company
- Years in Current Role
- Years Since Last Promotion
- Years with Current Manager

After entering the required information, the user clicks the **Generate Attrition Prediction** button.

The entered employee information is then passed to the prediction process.

![Figure 11 – Employee Input Interface](screenshots/s11.png)

### 7.7 Prediction Results

**Figure 12: Employee Attrition Prediction Results**

After submitting the employee information, the application generates predictions using three trained machine learning models.

The results include the predicted employee status and the corresponding model probability.

Example prediction results:

| Model | Prediction | Probability |
|---|---|---:|
| Decision Tree | Likely to Stay | 0.00% |
| Random Forest | Likely to Stay | 48.00% |
| XGBoost | Likely to Stay | 4.54% |

The example demonstrates how different models can produce different probability estimates for the same employee input.

![Figure 12 – Prediction Results](screenshots/s12.png)

### 7.8 Model Comparison and Interpretation

**Figure 13: Model Comparison and Prediction Interpretation**

This section compares the prediction outputs generated by the three machine learning models.

It helps users understand whether the models agree on the predicted employee status and identifies the model that produces the highest estimated attrition probability.

In the example shown, all three models predict that the employee is likely to stay, while Random Forest produces the highest estimated attrition probability of 48.00%.

This comparison demonstrates the importance of examining predictions from multiple algorithms rather than depending on a single model.

![Figure 13 – Model Comparison and Interpretation](screenshots/s13.png)

### 7.9 Model Intelligence – Performance Evaluation

**Figure 14: Model Intelligence and Performance Evaluation**

The Model Intelligence section presents the performance evaluation of the three trained machine learning algorithms.

The application compares Decision Tree, Random Forest, and XGBoost using accuracy, precision, recall, and F1-score.

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Decision Tree | 36.73% | 14.36% | 59.57% | 23.14% |
| Random Forest | 82.65% | 33.33% | 8.51% | 13.56% |
| XGBoost | 86.05% | 68.75% | 23.40% | 34.92% |

This section allows users to examine the strengths and limitations of each classification algorithm.

![Figure 14 – Model Intelligence Dashboard](screenshots/s14.png)

### 7.10 Best Performing Model

**Figure 15: Best Performing Machine Learning Model**

This section identifies the model with the strongest performance based on the evaluated metrics.

XGBoost achieves the highest accuracy, precision, and F1-score among the three models.

However, Decision Tree achieves the highest recall, making it important to consider the project's prediction objective when selecting a model.

This comparison demonstrates that model selection should not depend only on accuracy, particularly when working with an imbalanced dataset.

![Figure 15 – Best Performing Model](screenshots/s15.png)

### 7.11 Model Comparison Chart

**Figure 16: Graphical Comparison of Machine Learning Models**

This section provides a graphical comparison of the performance metrics of Decision Tree, Random Forest, and XGBoost.

The visualization makes it easier to compare the accuracy, precision, recall, and F1-score of the three models.

It provides a clear representation of their relative performance and helps users understand the differences between the algorithms.

![Figure 16 – Model Comparison Chart](screenshots/s16.png)

### 7.12 Overall Application Objective

**Figure 17: People Intelligence – Overall Application Objective**

The final section represents the overall objective of the People Intelligence platform.

The application combines workforce information, data analysis, machine learning predictions, and model performance evaluation within a single interface.

Its purpose is to help users understand workforce patterns, examine factors associated with employee attrition, and support data-driven workforce planning.

The predictions are model-generated estimates and should be interpreted as analytical support rather than definitive judgments about individual employees.

![Figure 17 – Overall Application Objective](screenshots/s17.png)

## 8. Technologies and Libraries Used

The project uses the following technologies and Python libraries.

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web application |
| Pandas | Dataset loading and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and evaluation |
| XGBoost | Gradient boosting classification |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Pickle | Model serialization, if used in the application |
| Joblib | Model serialization, if used in the application |

## 9. Project Structure

The project repository is organized as follows:

```text
Employee-Attrition-Prediction/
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
└── screenshots/
    ├── 01-executive-overview.png
    ├── 02-workforce-distribution.png
    ├── 03-analytical-modules.png
    ├── 04-workforce-summary.png
    ├── 05-department-wise-attrition.png
    ├── 06-employee-age-analysis.png
    ├── 07-overtime-attrition-analysis.png
    ├── 08-job-satisfaction-analysis.png
    ├── 09-key-workforce-observations.png
    ├── 10-employee-assessment-overview.png
    ├── 11-employee-assessment-input.png
    ├── 12-prediction-results.png
    ├── 13-model-comparison-interpretation.png
    ├── 14-model-intelligence-dashboard.png
    ├── 15-best-performing-model.png
    ├── 16-model-comparison-chart.png
    └── 17-overall-application-objective.png
```

## 10. Installation and Execution

Follow these steps to download and run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/shreyasudheer504-dev/Employee-Attrition-Prediction.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Employee-Attrition-Prediction
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will start locally, and Streamlit will provide a URL through which the platform can be accessed in a web browser.

## 11. Requirements

The `requirements.txt` file should contain the libraries required by the actual application.

Example:

```text
streamlit
pandas
numpy
scikit-learn
matplotlib
seaborn
xgboost
joblib
```

Remove any package that is not used by your implementation. If the application uses Pickle from Python's standard library, it does not need to be installed separately.

## 12. Key Features

- Interactive workforce analytics dashboard.
- Employee distribution and attrition analysis.
- Department-wise attrition visualization.
- Employee age analysis.
- Overtime and attrition comparison.
- Job satisfaction analysis.
- Employee information input form.
- Attrition prediction using three machine learning algorithms.
- Individual model prediction probabilities.
- Model performance evaluation.
- Accuracy, precision, recall, and F1-score comparison.
- Graphical model performance visualization.

## 13. Future Enhancements

The project can be extended with additional functionalities, such as:

- Improving model recall through class imbalance handling and model tuning.
- Applying feature importance and explainable AI techniques.
- Adding more employee-related features for analysis.
- Exploring model probability calibration.
- Introducing interactive employee retention recommendations.
- Developing a more comprehensive workforce analytics dashboard.
- Deploying the application to a cloud platform.

## 14. Conclusion

The **Employee Attrition Prediction Using Machine Learning** project demonstrates how machine learning and data analytics can be combined to understand employee attrition patterns.

The People Intelligence platform provides an integrated environment for workforce analysis, employee information assessment, attrition prediction, and model performance comparison.

By implementing Decision Tree, Random Forest, and XGBoost, the project demonstrates how different machine learning algorithms perform on the same employee dataset.

The application also highlights the importance of evaluating multiple performance metrics, especially recall and F1-score, when dealing with imbalanced classification problems.

Overall, this project provides a practical demonstration of applying machine learning techniques to workforce analytics and supporting data-driven employee retention planning.

## 15. Connect With Me

**LinkedIn:** [Shreya Sudheer](https://linkedin.com/in/shreya-sudheer-7641b9345/)

**GitHub:** [shreyasudheer504-dev](https://github.com/shreyasudheer504-dev)

---

*Developed as a Machine Learning and Data Analytics project.*
