import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from xgboost import XGBClassifier

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="People Intelligence | Attrition Analytics",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# LOAD DATASET AND TRAINED MODELS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

# Load employee dataset
df = pd.read_csv(
    BASE_DIR / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

# Load Decision Tree and Random Forest
models = joblib.load(BASE_DIR / "classical_models.pkl")

# Load XGBoost separately
xgb_model = XGBClassifier()
xgb_model.load_model(str(BASE_DIR / "xgboost_model.json"))

# Add XGBoost to model dictionary
models["xgboost"] = xgb_model

# ==================================================
# DATASET SUMMARY
# These figures are from the IBM HR Analytics dataset
# ==================================================

TOTAL_EMPLOYEES = 1470
EMPLOYEES_LEFT = 237
EMPLOYEES_RETAINED = 1233

ATTRITION_RATE = EMPLOYEES_LEFT / TOTAL_EMPLOYEES * 100
RETENTION_RATE = EMPLOYEES_RETAINED / TOTAL_EMPLOYEES * 100

# ==================================================
# PROFESSIONAL DESIGN SYSTEM
# ==================================================

st.markdown("""
<style>

/* Overall application */
.stApp {
    background: #F5F7FA;
    color: #172B4D;
    font-family: 'Arial', sans-serif;
}

.block-container {
    padding: 2rem 2.8rem 3rem 2.8rem;
    max-width: 1600px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #14243A;
    border-right: 1px solid #263B55;
}

section[data-testid="stSidebar"] * {
    color: #EAF0F7;
}

section[data-testid="stSidebar"] .stRadio label {
    font-size: 14px;
    font-weight: 500;
}

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 10px;
}

/* Header */
.brand-name {
    font-size: 21px;
    font-weight: 750;
    letter-spacing: 1px;
    color: #FFFFFF;
}

.brand-caption {
    font-size: 11px;
    color: #A9B9CC;
    margin-top: 7px;
    letter-spacing: 1.3px;
}

.page-heading {
    font-size: 32px;
    font-weight: 750;
    color: #172B4D;
    letter-spacing: -0.8px;
    margin-bottom: 5px;
}

.page-description {
    color: #718096;
    font-size: 14px;
    margin-bottom: 22px;
}

.section-heading {
    color: #172B4D;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 14px;
}

/* Hero panel */
.hero-panel {
    background: linear-gradient(110deg, #14243A, #24466C);
    padding: 29px 32px;
    border-radius: 13px;
    margin: 12px 0 25px 0;
}

.hero-label {
    color: #B8C9DC;
    font-size: 11px;
    letter-spacing: 1.8px;
    font-weight: 700;
}

.hero-title {
    color: #FFFFFF;
    font-size: 27px;
    font-weight: 700;
    margin-top: 12px;
}

.hero-description {
    color: #D2DDE9;
    font-size: 14px;
    line-height: 1.7;
    max-width: 720px;
    margin-top: 9px;
}

/* KPI cards */
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 21px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(20, 36, 58, 0.035);
}

.kpi-label {
    color: #718096;
    font-size: 12px;
    font-weight: 650;
    letter-spacing: 0.6px;
    text-transform: uppercase;
}

.kpi-value {
    color: #172B4D;
    font-size: 30px;
    font-weight: 750;
    margin-top: 12px;
}

.kpi-note {
    color: #8A98A9;
    font-size: 11px;
    margin-top: 5px;
}

/* Content panels */
.content-panel {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 22px;
    min-height: 150px;
}

.panel-title {
    color: #172B4D;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 8px;
}

.panel-description {
    color: #718096;
    font-size: 13px;
    line-height: 1.7;
}

/* Status indicator */
.status-line {
    color: #64748B;
    font-size: 12px;
    padding-top: 12px;
}

/* Streamlit metrics */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 20px;
}

div[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-size: 13px !important;
}

div[data-testid="stMetricValue"] {
    color: #172B4D !important;
    font-size: 29px !important;
    font-weight: 750 !important;
}

/* Buttons */
.stButton button {
    background: #24466C;
    color: white;
    border: none;
    border-radius: 7px;
    padding: 9px 20px;
    font-weight: 600;
}

.stButton button:hover {
    background: #173653;
    color: white;
}

/* Footer */
.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 11px;
    padding-top: 25px;
    border-top: 1px solid #E2E8F0;
    margin-top: 45px;
}

#MainMenu, footer {
    visibility: hidden;
}
/* Employee Assessment input labels */
.stApp label,
.stApp [data-testid="stWidgetLabel"] p {
    color: #172B4D !important;
    font-weight: 600 !important;
    font-size: 14px !important;
}

/* Input field text */
.stApp input,
.stApp div[data-baseweb="select"] {
    color: #172B4D !important;
}

/* Dropdown selected text */
.stApp div[data-baseweb="select"] span {
    color: #172B4D !important;
}

/* Input field background */
.stApp input,
.stApp div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# REUSABLE COMPONENTS
# ==================================================

def page_header(title, description):
    st.markdown(
        f'<div class="page-heading">{title}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="page-description">{description}</div>',
        unsafe_allow_html=True
    )


def kpi_card(label, value, note):
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">{note}</div>
        </div>
    """, unsafe_allow_html=True)


def panel(title, description):
    st.markdown(f"""
        <div class="content-panel">
            <div class="panel-title">{title}</div>
            <div class="panel-description">{description}</div>
        </div>
    """, unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
        <div style="padding: 12px 5px 22px 5px;">
            <div class="brand-name">PEOPLE INTELLIGENCE</div>
            <div class="brand-caption">WORKFORCE ANALYTICS PLATFORM</div>
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
        <div style="font-size:10px; letter-spacing:1.5px;
        font-weight:700; color:#91A4BA; padding:8px 0;">
        WORKSPACE
        </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "Executive Overview",
            "Workforce Insights",
            "Attrition Prediction",
            "Model Intelligence",
            "Project Information"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("""
        <div style="padding:10px 5px; line-height:1.9;">
            <div style="font-size:10px; letter-spacing:1px;
            color:#91A4BA; font-weight:700;">PROJECT DETAILS</div>
            <div style="font-size:12px; color:#FFFFFF;">
            Employee Attrition Prediction
            </div>
            <div style="font-size:11px; color:#A9B9CC;">
            Machine Learning Classification
            </div>
        </div>
    """, unsafe_allow_html=True)


# ==================================================
# EXECUTIVE OVERVIEW
# ==================================================

if page == "Executive Overview":

    page_header(
        "Executive Overview",
        "Workforce intelligence and employee attrition monitoring."
    )

    st.markdown("""
        <div class="hero-panel">
            <div class="hero-label">WORKFORCE INTELLIGENCE</div>
            <div class="hero-title">
                Understanding Employee Attrition
            </div>
            <div class="hero-description">
                Analyse workforce patterns and explore employee
                attrition through machine learning. This platform
                brings workforce statistics, predictive modelling
                and model evaluation into one analytical workspace.
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Workforce at a Glance</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi_card(
            "Total Workforce",
            f"{TOTAL_EMPLOYEES:,}",
            "Employees in the dataset"
        )

    with c2:
        kpi_card(
            "Employees Retained",
            f"{EMPLOYEES_RETAINED:,}",
            f"{RETENTION_RATE:.1f}% of total workforce"
        )

    with c3:
        kpi_card(
            "Employees Departed",
            f"{EMPLOYEES_LEFT:,}",
            "Recorded attrition cases"
        )

    with c4:
        kpi_card(
            "Attrition Rate",
            f"{ATTRITION_RATE:.1f}%",
            "Share of employees who left"
        )

    st.write("")
    st.write("")

    left, right = st.columns([1.35, 1])

    with left:

        with st.container(border=True):

            st.markdown(
                '<div class="section-heading">'
                'Workforce Distribution</div>',
                unsafe_allow_html=True
            )

            workforce_data = pd.DataFrame({
                "Employee Category": [
                    "Retained",
                    "Departed"
                ],
                "Employees": [
                    EMPLOYEES_RETAINED,
                    EMPLOYEES_LEFT
                ]
            })

            st.bar_chart(
                workforce_data.set_index("Employee Category"),
                color="#315B8A",
                height=270
            )

            st.caption(
                "Distribution of employee retention and attrition "
                "in the original dataset."
            )

    with right:

        with st.container(border=True):

            st.markdown(
                '<div class="section-heading">'
                'Analytical Summary</div>',
                unsafe_allow_html=True
            )

            st.markdown("**Dataset**")
            st.write("IBM HR Analytics Employee Attrition")

            st.divider()

            st.markdown("**Dataset Dimensions**")
            st.write("1,470 records | 35 features")

            st.divider()

            st.markdown("**Prediction Target**")
            st.write("Attrition (Yes / No)")

            st.divider()

            st.markdown("**Learning Approach**")
            st.write("Supervised Machine Learning")

    st.write("")

    st.markdown(
        '<div class="section-heading">Analytical Modules</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    with a:
        panel(
            "Workforce Insights",
            "Explore workforce composition and employee attrition "
            "patterns through data visualisation."
        )

    with b:
        panel(
            "Predictive Analytics",
            "Assess employee information using the trained "
            "classification model."
        )

    with c:
        panel(
            "Model Intelligence",
            "Compare classification algorithms using "
            "appropriate evaluation metrics."
        )

elif page == "Workforce Insights":

    page_header(
        "Workforce Insights",
        "Explore employee demographics, departmental distribution and attrition patterns."
    )

    # Prepare dataset
    insights_df = df.copy()

    insights_df["Employee Status"] = insights_df["Attrition"].map({
        "No": "Retained",
        "Yes": "Departed"
    })

    # --------------------------------------------------
    # WORKFORCE SUMMARY
    # --------------------------------------------------

    st.markdown("### Workforce Summary")

    total = len(insights_df)
    departed = (insights_df["Attrition"] == "Yes").sum()
    retained = (insights_df["Attrition"] == "No").sum()
    attrition_rate = departed / total * 100

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Total Employees", f"{total:,}")

    with c2:
        st.metric("Employees Retained", f"{retained:,}")

    with c3:
        st.metric("Employees Departed", f"{departed:,}")

    with c4:
        st.metric("Attrition Rate", f"{attrition_rate:.2f}%")

    st.markdown("---")

    # --------------------------------------------------
    # DEPARTMENT ANALYSIS
    # --------------------------------------------------

    st.markdown("### Department-wise Attrition")

    department_data = (
        insights_df.groupby("Department")
        .agg(
            Total_Employees=("Attrition", "count"),
            Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
        )
        .reset_index()
    )

    department_data["Attrition_Rate"] = (
        department_data["Employees_Left"] /
        department_data["Total_Employees"] * 100
    )

    left, right = st.columns(2)

    with left:
        st.markdown("**Employee Count by Department**")

        st.bar_chart(
            department_data.set_index("Department")[
                ["Total_Employees"]
            ],
            color="#315B8A",
            height=300
        )

    with right:
        st.markdown("**Attrition Rate by Department (%)**")

        st.bar_chart(
            department_data.set_index("Department")[
                ["Attrition_Rate"]
            ],
            color="#C47B52",
            height=300
        )

    st.dataframe(
        department_data.rename(columns={
            "Total_Employees": "Total Employees",
            "Employees_Left": "Employees Departed",
            "Attrition_Rate": "Attrition Rate (%)"
        }).style.format({
            "Attrition Rate (%)": "{:.2f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # --------------------------------------------------
    # AGE DISTRIBUTION
    # --------------------------------------------------

    st.markdown("### Employee Age Analysis")

    left, right = st.columns(2)

    with left:
        st.markdown("**Age Distribution**")

        age_counts = insights_df["Age"].value_counts().sort_index()

        st.bar_chart(
            age_counts,
            color="#315B8A",
            height=300
        )

    with right:
        st.markdown("**Average Age by Employee Status**")

        age_status = (
            insights_df.groupby("Employee Status")["Age"]
            .mean()
            .reset_index()
        )

        st.bar_chart(
            age_status.set_index("Employee Status"),
            color="#315B8A",
            height=300
        )

    st.markdown("---")

    # --------------------------------------------------
    # OVERTIME ANALYSIS
    # --------------------------------------------------

    st.markdown("### Overtime and Attrition Analysis")

    overtime_data = (
        insights_df.groupby("OverTime")["Attrition"]
        .value_counts()
        .unstack(fill_value=0)
        .rename(columns={
            "No": "Retained",
            "Yes": "Departed"
        })
    )

    st.bar_chart(
        overtime_data,
        color=["#315B8A", "#C47B52"],
        height=300
    )

    overtime_summary = (
        insights_df.groupby("OverTime")
        .agg(
            Total_Employees=("Attrition", "count"),
            Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
        )
        .reset_index()
    )

    overtime_summary["Attrition_Rate"] = (
        overtime_summary["Employees_Left"] /
        overtime_summary["Total_Employees"] * 100
    )

    st.dataframe(
        overtime_summary.rename(columns={
            "OverTime": "Overtime",
            "Total_Employees": "Total Employees",
            "Employees_Left": "Employees Departed",
            "Attrition_Rate": "Attrition Rate (%)"
        }).style.format({
            "Attrition Rate (%)": "{:.2f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # --------------------------------------------------
    # JOB SATISFACTION ANALYSIS
    # --------------------------------------------------

    st.markdown("### Job Satisfaction Analysis")

    satisfaction_data = (
        insights_df.groupby("JobSatisfaction")["Attrition"]
        .value_counts()
        .unstack(fill_value=0)
        .rename(columns={
            "No": "Retained",
            "Yes": "Departed"
        })
    )

    satisfaction_data.index = [
        f"Level {level}"
        for level in satisfaction_data.index
    ]

    st.bar_chart(
        satisfaction_data,
        color=["#315B8A", "#C47B52"],
        height=300
    )

    st.caption(
        "Job satisfaction levels range from 1 (Low) to 4 (Very High)."
    )

    st.markdown("---")

    # --------------------------------------------------
    # ANALYTICAL OBSERVATIONS
    # --------------------------------------------------

    st.markdown("### Key Workforce Observations")

    highest_department = department_data.loc[
        department_data["Attrition_Rate"].idxmax()
    ]

    highest_overtime = overtime_summary.loc[
        overtime_summary["Attrition_Rate"].idxmax()
    ]

    st.info(
        f"The {highest_department['Department']} department has the "
        f"highest observed attrition rate "
        f"({highest_department['Attrition_Rate']:.2f}%)."
    )

    st.info(
        f"Employees with overtime = {highest_overtime['OverTime']} "
        f"have the higher observed attrition rate "
        f"({highest_overtime['Attrition_Rate']:.2f}%)."
    )

    st.caption(
        "These are descriptive statistics from the IBM HR Analytics "
        "dataset. They show associations, not proof of causation."
    )


# ==================================================
# ATTRITION PREDICTION
# ==================================================

elif page == "Attrition Prediction":

    page_header(
        "Employee Attrition Prediction",
        "Assess employee information using trained machine learning models."
    )

    st.markdown("### Employee Assessment")

    st.write(
        "Enter the available employee information. "
        "Leave unknown numerical fields blank or select Not Provided "
        "for categorical fields."
    )

    # Categorical encoding mappings used during model training
    category_mappings = {
        "BusinessTravel": {
            "Non-Travel": 0,
            "Travel_Frequently": 1,
            "Travel_Rarely": 2
        },
        "Department": {
            "Human Resources": 0,
            "Research & Development": 1,
            "Sales": 2
        },
        "EducationField": {
            "Human Resources": 0,
            "Life Sciences": 1,
            "Marketing": 2,
            "Medical": 3,
            "Other": 4,
            "Technical Degree": 5
        },
        "Gender": {
            "Female": 0,
            "Male": 1
        },
        "JobRole": {
            "Healthcare Representative": 0,
            "Human Resources": 1,
            "Laboratory Technician": 2,
            "Manager": 3,
            "Manufacturing Director": 4,
            "Research Director": 5,
            "Research Scientist": 6,
            "Sales Executive": 7,
            "Sales Representative": 8
        },
        "MaritalStatus": {
            "Divorced": 0,
            "Married": 1,
            "Single": 2
        },
        "OverTime": {
            "No": 0,
            "Yes": 1
        }
    }

    # Exact feature order used during model training
    feature_cols = [
        'Age', 'BusinessTravel', 'DailyRate', 'Department',
        'DistanceFromHome', 'Education', 'EducationField',
        'EnvironmentSatisfaction', 'Gender', 'HourlyRate',
        'JobInvolvement', 'JobLevel', 'JobRole',
        'JobSatisfaction', 'MaritalStatus', 'MonthlyIncome',
        'MonthlyRate', 'NumCompaniesWorked', 'OverTime',
        'PercentSalaryHike', 'PerformanceRating',
        'RelationshipSatisfaction', 'StockOptionLevel',
        'TotalWorkingYears', 'TrainingTimesLastYear',
        'WorkLifeBalance', 'YearsAtCompany',
        'YearsInCurrentRole', 'YearsSinceLastPromotion',
        'YearsWithCurrManager'
    ]

    input_data = {}
    missing_fields = []
    input_errors = []
    provided_fields = set()

    # Employee assessment form
    with st.form("employee_assessment_form"):

        st.markdown("#### Enter Employee Details")

        left_col, right_col = st.columns(2)

        for index, col in enumerate(feature_cols):

            current_col = left_col if index % 2 == 0 else right_col

            with current_col:

                # Categorical inputs
                if col in category_mappings:

                    options = [
                        "Not Provided"
                    ] + list(category_mappings[col].keys())

                    selected = st.selectbox(
                        col,
                        options,
                        key=f"input_{col}"
                    )

                    if selected == "Not Provided":

                        most_common = df[col].mode()[0]

                        input_data[col] = category_mappings[col][most_common]

                        missing_fields.append(col)

                    else:

                        input_data[col] = category_mappings[col][selected]
                        provided_fields.add(col)

                # Numerical inputs
                else:

                    input_value = st.text_input(
                        col,
                        value="",
                        placeholder="Enter value or leave blank",
                        key=f"input_{col}"
                    )

                    if input_value.strip() == "":

                        input_data[col] = int(df[col].median())

                        missing_fields.append(col)

                    else:

                        try:

                            numeric_value = float(input_value)

                            if not numeric_value.is_integer():

                                input_errors.append(
                                    f"{col} must be a whole number."
                                )

                            else:

                                numeric_value = int(numeric_value)

                                minimum = int(df[col].min())
                                maximum = int(df[col].max())

                                if not minimum <= numeric_value <= maximum:

                                    input_errors.append(
                                        f"{col} must be between "
                                        f"{minimum} and {maximum}."
                                    )

                                else:

                                    input_data[col] = numeric_value
                                    provided_fields.add(col)

                        except ValueError:

                            input_errors.append(
                                f"Please enter a valid number for {col}."
                            )

        submitted = st.form_submit_button(
            "Generate Attrition Prediction",
            use_container_width=True
        )

    # Process submitted employee information
    if submitted:

        # Display input errors
        if input_errors:

            st.error("Please correct the following input errors:")

            for error in input_errors:
                st.write(f"- {error}")

        else:

            # Create input DataFrame in exact training feature order
            input_df = pd.DataFrame(
                [input_data],
                columns=feature_cols
            )

        # Employee information validation
        
            validation_errors = []

            if (
                {"YearsAtCompany", "TotalWorkingYears"}.issubset(provided_fields)
                and input_data["YearsAtCompany"] > input_data["TotalWorkingYears"]
            ):
                validation_errors.append(
                    "Years at company cannot exceed total working years."
                )

            if (
                {"YearsInCurrentRole", "YearsAtCompany"}.issubset(provided_fields)
                and input_data["YearsInCurrentRole"] > input_data["YearsAtCompany"]
            ):
                validation_errors.append(
                    "Years in current role cannot exceed years at company."
                )

            if (
                {"YearsSinceLastPromotion", "YearsAtCompany"}.issubset(provided_fields)
                and input_data["YearsSinceLastPromotion"] > input_data["YearsAtCompany"]
            ):
                validation_errors.append(
                    "Years since last promotion cannot exceed years at company."
                )

            if (
                {"YearsWithCurrManager", "YearsAtCompany"}.issubset(provided_fields)
                and input_data["YearsWithCurrManager"] > input_data["YearsAtCompany"]
            ):
                validation_errors.append(
                    "Years with current manager cannot exceed years at company."
                )

            if validation_errors:

                st.error("Please correct the following employee details:")

                for error in validation_errors:
                    st.write(f"- {error}")

            else:

                # Missing information summary
                if missing_fields:

                    st.info(
                        f"{len(missing_fields)} fields were not provided. "
                        "Dataset-based default values have been used "
                        "for these fields."
                    )

                # Prediction results
                st.markdown("---")
                st.markdown("### Prediction Results")

                result_cols = st.columns(3)

                model_names = {
                    "decision_tree": "Decision Tree",
                    "random_forest": "Random Forest",
                    "xgboost": "XGBoost"
                }

                prediction_results = {}

                for index, (model_key, model_name) in enumerate(
                    model_names.items()
                ):

                    model = models[model_key]

                    # Match input format used during model training
                    if hasattr(model, "feature_names_in_"):

                        model_input = input_df[feature_cols]

                    else:

                        model_input = input_df[feature_cols].to_numpy()

                    # Generate prediction
                    prediction = int(
                        model.predict(model_input)[0]
                    )

                    # Calculate attrition probability
                    probabilities = model.predict_proba(model_input)[0]

                    class_index = list(model.classes_).index(1)

                    attrition_probability = (
                        probabilities[class_index] * 100
                    )

                    result = (
                        "Likely to Leave"
                        if prediction == 1
                        else "Likely to Stay"
                    )

                    # Store results for comparison
                    prediction_results[model_name] = {
                        "prediction": prediction,
                        "probability": attrition_probability
                    }

                    with result_cols[index]:

                        st.markdown(f"**{model_name}**")

                        st.metric(
                            "Prediction",
                            result
                        )

                        st.metric(
                            "Estimated Attrition Probability",
                            f"{attrition_probability:.2f}%"
                        )

                # Model comparison
                st.markdown("---")
                st.markdown("### Model Comparison and Interpretation")

                predictions = [
                    result["prediction"]
                    for result in prediction_results.values()
                ]

                if all(value == predictions[0] for value in predictions):

                    common_result = (
                        "Likely to Leave"
                        if predictions[0] == 1
                        else "Likely to Stay"
                    )

                    st.success(
                        f"All three models agree: {common_result}"
                    )

                    st.write(
                        "Although the models agree on the predicted "
                        "class, their estimated probabilities may differ."
                    )

                else:

                    st.warning(
                        "The models disagree on the predicted outcome."
                    )

                    st.write(
                        "Different algorithms identify different patterns "
                        "in the employee information. Interpret the "
                        "predictions with caution."
                    )

                # Highest estimated probability
                probabilities = {
                    name: result["probability"]
                    for name, result in prediction_results.items()
                }

                highest_model = max(
                    probabilities,
                    key=probabilities.get
                )

                st.markdown("#### Probability Comparison")

                st.write(
                    f"Highest estimated attrition probability: "
                    f"**{highest_model} "
                    f"({probabilities[highest_model]:.2f}%)**"
                )

                st.caption(
                    "The highest probability does not necessarily "
                    "indicate the most accurate model. These estimates "
                    "are not necessarily calibrated and should not be "
                    "treated as actual employee attrition risks."
                )

                st.markdown("---")

                st.info(
                    "These results are machine learning model estimates "
                    "based on the supplied employee information. They "
                    "are intended for analytical decision support, not "
                    "as definitive judgments about an employee."
                )


# ==================================================
# MODEL INTELLIGENCE
# ==================================================


elif page == "Model Intelligence":

    page_header(
        "Model Intelligence",
        "Performance evaluation and comparative analysis of trained classification models."
    )

    # Actual evaluation results from Google Colab
    results = {
        "Decision Tree": {
            "Accuracy": 0.3673,
            "Precision": 0.1436,
            "Recall": 0.5957,
            "F1-score": 0.2314
        },
        "Random Forest": {
            "Accuracy": 0.8265,
            "Precision": 0.3333,
            "Recall": 0.0851,
            "F1-score": 0.1356
        },
        "XGBoost": {
            "Accuracy": 0.8605,
            "Precision": 0.6875,
            "Recall": 0.2340,
            "F1-score": 0.3492
        }
    }

    confusion_matrices = {
        "Decision Tree": [[80, 167], [19, 28]],
        "Random Forest": [[239, 8], [43, 4]],
        "XGBoost": [[242, 5], [36, 11]]
    }

    # Model performance summary
    st.markdown("### Model Performance Overview")

    comparison_df = pd.DataFrame(results).T
    comparison_display = comparison_df.apply(
        lambda column: column.map(lambda value: f"{value * 100:.2f}%")
    )

    st.dataframe(
        comparison_display,
        use_container_width=True
    )

    # Best model metrics
    st.markdown("### Best Performing Model")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Accuracy", "86.05%")

    with c2:
        st.metric("Precision", "68.75%")

    with c3:
        st.metric("Recall", "23.40%")

    with c4:
        st.metric("F1-score", "34.92%")

    st.caption("XGBoost leads in accuracy, precision and F1-score among the three evaluated models.")

    # Performance comparison chart
    st.markdown("### Model Comparison Chart")

    chart_df = comparison_df * 100

    st.bar_chart(
        chart_df,
        y=["Accuracy", "Precision", "Recall", "F1-score"],
        height=350
    )

    # Confusion matrices
    st.markdown("### Confusion Matrix Analysis")

    st.caption(
        "Rows represent actual employee status. "
        "Columns represent predicted employee status."
    )

    matrix_cols = st.columns(3)

    for index, (model_name, matrix) in enumerate(
        confusion_matrices.items()
    ):

        with matrix_cols[index]:

            st.markdown(f"**{model_name}**")

            matrix_df = pd.DataFrame(
                matrix,
                index=["Actual No", "Actual Yes"],
                columns=["Predicted No", "Predicted Yes"]
            )

            st.dataframe(
                matrix_df,
                use_container_width=True
            )

    # Interpretation
    st.markdown("### Analytical Interpretation")

    st.write("""
    - Decision Tree identifies more actual attrition cases than the
      other two models, but produces many false positives.
    - Random Forest achieves higher accuracy but has low recall.
    - XGBoost achieves the highest accuracy and precision among
      the evaluated models, but still misses many actual attrition cases.

    These results indicate that further model improvement is needed,
    particularly in identifying employees who leave the organisation.
    """)


# ==================================================
# PROJECT INFORMATION
# ==================================================

elif page == "Project Information":

    page_header(
        "Project Information",
        "Project background, technical approach and implementation details."
    )

    st.markdown("### Project Overview")

    st.write("""
        Employee Attrition Prediction is a supervised machine learning
        project that analyses employee-related information to identify
        patterns associated with employee turnover.

        The objective is to develop classification models that can
        estimate whether an employee is likely to leave an organisation.
    """)

    st.markdown("### Dataset")

    st.write("""
        **IBM HR Analytics Employee Attrition Dataset**

        - Records: 1,470
        - Features: 35
        - Target variable: Attrition
        - Target classes: Yes and No
    """)

    st.markdown("### Machine Learning Algorithms")

    st.write("""
        1. Decision Tree Classifier
        2. Random Forest Classifier
        3. XGBoost Classifier
    """)

    st.markdown("### Technology Stack")

    st.write("""
        Python, Pandas, NumPy, Scikit-learn, XGBoost,
        Matplotlib, Seaborn and Streamlit.
    """)


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
    <div class="footer">
        PEOPLE INTELLIGENCE PLATFORM
        <br>
        Employee Attrition Prediction | Machine Learning Project
    </div>
""", unsafe_allow_html=True)