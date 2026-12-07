# Employee-Attrition-Prediction
An Employee Attrition Prediction system using Machine Learning and Streamlit. It applies Decision Tree, Random Forest, and XGBoost to predict employee attrition, analyze workforce trends, and provide interactive insights through a user-friendly dashboard.

## Employee Attrition Prediction Using Machine Learning

An interactive machine learning application that predicts employee attrition and provides workforce analytics through a Streamlit dashboard.

## 1. Project Overview

Employee attrition is a major challenge for organizations because employee turnover can affect productivity, recruitment costs, team performance, and business growth.

This project develops an interactive **Employee Attrition Prediction System** using Machine Learning techniques. It analyzes employee-related information to identify patterns associated with attrition and predicts whether an employee is likely to leave the organization.

The application integrates three machine learning algorithms — Decision Tree, Random Forest, and XGBoost — with a Streamlit-based interface. It also provides workforce analytics, model performance comparisons, and employee-level predictions.

## 2. Project Objectives

- Predict employee attrition using machine learning algorithms.
- Analyze workforce characteristics and employee-related trends.
- Identify factors associated with employee attrition.
- Compare the performance of different classification models.
- Present analytical results through an interactive dashboard.
- Support data-driven workforce analysis and decision-making.

## 3. Key Features

### Executive Overview
- Displays important workforce statistics.
- Provides an overview of employee attrition.
- Presents key organizational metrics through interactive visualizations.

### Workforce Insights
- Department-wise attrition analysis.
- Employee age distribution.
- Overtime and attrition analysis.
- Job satisfaction analysis.
- Workforce trends and observations.

### Attrition Prediction
- Accepts employee details through an interactive form.
- Generates predictions using three trained machine learning models.
- Displays attrition probabilities.
- Compares predictions across the models.
- Provides an overall prediction summary.

### Model Intelligence
- Compares Decision Tree, Random Forest, and XGBoost.
- Displays accuracy, precision, recall, and F1-score.
- Provides confusion matrices for model evaluation.
- Highlights differences in model performance.

### Project Information
- Provides an overview of the project.
- Explains the technologies and machine learning approaches used.

## 4. Machine Learning Models

Three supervised machine learning classification algorithms are used:

| Algorithm | Description |
|---|---|
| Decision Tree | Uses decision rules to classify employee attrition. |
| Random Forest | Combines multiple decision trees to improve prediction performance. |
| XGBoost | Uses gradient boosting to build an ensemble of predictive trees. |

The models are evaluated using a stratified 80:20 train-test split.

## 5. Model Performance

The following results were obtained during model evaluation:

| Evaluation Metric | Decision Tree | Random Forest | XGBoost |
|---|---:|---:|---:|
| Accuracy | 36.73% | 82.65% | 86.05% |
| Precision | 14.36% | 33.33% | 68.75% |
| Recall | 59.57% | 8.51% | 23.40% |
| F1-Score | 23.14% | 13.56% | 34.92% |

**Performance Observation:**

XGBoost achieved the highest accuracy, precision, and F1-score among the three evaluated models. Decision Tree achieved the highest recall.

The results also indicate that identifying employees who are likely to leave remains challenging. The dataset has an imbalanced target variable, which can affect the models' ability to identify employees belonging to the attrition class.

These metrics represent the evaluated test dataset and should not be interpreted as a guarantee of real-world prediction performance.

## 6. Dataset

This project uses the IBM HR Analytics Employee Attrition dataset.

**Dataset details:**
- Total records: 1,470 employees
- Total attributes: 35
- Target variable: `Attrition`
- Problem type: Binary Classification

The dataset contains employee-related information such as:

- Age and Gender
- Department and Job Role
- Monthly Income and Daily Rate
- Job Satisfaction
- Work-Life Balance
- Years at Company
- Total Working Years
- Overtime
- Business Travel
- Education and Marital Status

The target variable indicates whether an employee has left the organization (`Yes`) or stayed (`No`).

## 7. Technologies Used

**Programming Language**
- Python

**Machine Learning**
- Scikit-learn
- XGBoost

**Data Analysis and Processing**
- Pandas
- NumPy

**Data Visualization**
- Matplotlib
- Seaborn
- Streamlit Charts

**Application Development**
- Streamlit

**Model Storage**
- Pickle
- XGBoost JSON Model Format

## 8. Project Structure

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
└── README.md
```

## 9. Installation and Execution

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone git@github.com:shreyasudheer504-dev/Employee-Attrition-Prediction.git
```

### Step 2: Navigate to the Project Folder

```bash
cd employee-attrition-prediction
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser at the local Streamlit address displayed in the terminal.

## 10. Requirements

The project dependencies are listed in `requirements.txt`.

```text
streamlit
pandas
numpy
scikit-learn
joblib
matplotlib
seaborn
xgboost
```

## 11. Applications

This project demonstrates how machine learning can be applied to workforce analytics and employee attrition analysis.

Potential applications include:

- Understanding employee turnover patterns.
- Exploring workforce trends across departments.
- Supporting HR analytics.
- Identifying areas that may require further employee engagement analysis.
- Comparing predictive models for workforce-related classification tasks.

The application is intended for analytical and educational purposes. Its predictions should not be used as the sole basis for employment-related decisions.

## 12. Limitations and Future Improvements

**Current Limitations**
- The dataset is imbalanced, affecting attrition-class prediction.
- Model recall indicates scope for improvement.
- Predictions depend on the quality and characteristics of the training dataset.
- The system uses a sample HR dataset rather than live organizational data.

**Future Enhancements**
- Apply class-imbalance handling techniques.
- Improve recall and overall classification performance.
- Introduce explainable AI techniques such as SHAP.
- Add more advanced employee attrition analysis.
- Explore deployment through a cloud platform.
- Integrate real-time organizational data where appropriate.

## 13. Conclusion

The Employee Attrition Prediction project combines machine learning, data analysis, and interactive dashboard development to explore employee attrition patterns.

By integrating Decision Tree, Random Forest, and XGBoost, the system provides a comparative view of classification performance along with workforce insights and interactive predictions.

This project demonstrates the practical application of Python, machine learning, and data visualization in the field of HR analytics.

---

## Connect With Me

- **LinkedIn:** [My LinkedIn Profile](https://linkedin.com/in/shreya-sudheer-7641b9345/)
- **GitHub:** [My GitHub Profile](https://github.com/shreyasudheer504-dev)

**If you find this project interesting, feel free to explore the repository!**
