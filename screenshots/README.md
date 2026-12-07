#  Screenshots – AutoForenX

This section presents the major interfaces, working procedures, machine learning functionalities, and special features of the AutoForenX system. Each screenshot demonstrates how the application processes vehicle-related information, identifies suspicious fuel behaviour, monitors vehicle conditions, and generates useful analytical reports.

## 1. User Login and Authentication

**Description:**

The login page provides a secure entry point to the AutoForenX application. Users can access the system through the authentication interface.

**How It Works:**
- Users enter their registered credentials.
- The backend validates the submitted information.
- Valid users are redirected to the main dashboard.
- Authentication and user information are managed using the SQLite database.

**Technologies Used:** HTML, CSS, JavaScript, Flask, SQLite.

## 2. Main Dashboard

**Description:**

The dashboard acts as the central monitoring interface of AutoForenX. It displays important vehicle information, fuel behaviour, mileage details, and system alerts.

**How It Works:**
- Retrieves vehicle-related information from the backend.
- Displays current vehicle parameters.
- Calculates mileage using distance travelled and fuel consumed.
- Presents fuel consumption trends and monitoring information.
- Refreshes dashboard information periodically.

**Special Features:**
- Centralized vehicle monitoring.
- Mileage tracking.
- Fuel behaviour visualization.
- Real-time-style dashboard updates.

## 3. Vehicle Performance and Mileage Monitoring

**Description:**

This module monitors vehicle performance by analysing distance travelled and fuel consumption.

**How It Works:**
- Collects distance and fuel-related readings.
- Calculates mileage using:

  Mileage = Distance Travelled / Fuel Consumed

- Compares mileage values across monitoring cycles.
- Helps identify unusual changes in fuel efficiency.

**Special Features:**
- Mileage calculation.
- Historical performance monitoring.
- Fuel efficiency analysis.
- Identification of unusual mileage variations.

## 4. Fuel Spam Detection Using Machine Learning

**Description:**

This is one of the major intelligent features of AutoForenX. It uses a machine learning model to identify suspicious fuel-related behaviour.

**How It Works:**

1. Collects vehicle and fuel-related input parameters.
2. Preprocesses the input data into the required numerical format.
3. Extracts an 11-feature input vector.
4. Passes the processed features to the trained Logistic Regression model.
5. The model calculates the probability of suspicious fuel behaviour.
6. The output is classified into three categories:
   - Normal
   - Suspected
   - Detected

**Special Features:**
- Machine learning-based fuel anomaly prediction.
- Probability-based prediction output.
- Three-level classification.
- Identification of suspicious fuel behaviour.
- Supports vehicle fuel monitoring and analysis.

**Machine Learning Algorithm:** Logistic Regression.

## 5. Fuel Leakage Suspicion Analysis

**Description:**

This module identifies potentially abnormal fuel-level reductions by considering fuel changes alongside vehicle movement.

**How It Works:**
- Monitors changes in fuel level.
- Checks whether the vehicle has moved during the observed period.
- If fuel decreases significantly without corresponding vehicle movement, the system raises a leakage suspicion.
- Displays an alert for further inspection.

**Special Features:**
- Fuel-level drop monitoring.
- Movement-based analysis.
- Suspicious fuel reduction alerts.
- Helps distinguish normal fuel consumption from potentially abnormal fuel loss.

## 6. Smoke Analysis and Monitoring

**Description:**

The smoke monitoring module helps analyse vehicle smoke conditions and identify abnormal smoke-related readings.

**How It Works:**
- Records smoke-related observations.
- Supports analysis of black, white, and blue smoke categories.
- Monitors readings across the latest five observation cycles.
- Generates an alert when three or more readings exceed the defined threshold.

**Special Features:**
- Three smoke categories.
- Historical monitoring of five cycles.
- Threshold-based alert generation.
- Helps identify potentially abnormal engine conditions.

## 7. Manufacturer Comparison

**Description:**

This feature allows vehicle performance information to be compared with manufacturer-related reference values.

**How It Works:**
- Uses manufacturer-related mileage information.
- Compares observed vehicle mileage with reference mileage.
- Helps users understand differences in fuel efficiency.

**Special Features:**
- Manufacturer-based comparison.
- Fuel efficiency evaluation.
- Identification of mileage variations.

## 8. Automated Service Report Generation

**Description:**

AutoForenX provides an automated reporting facility to generate vehicle analysis and maintenance-related reports.

**How It Works:**
- Collects relevant vehicle monitoring information.
- Organizes fuel, mileage, smoke, and alert details.
- Generates a structured PDF report.
- Supports sending the report through email.

**Technologies Used:** Python, Flask, ReportLab, Email Integration.

**Special Features:**
- Automated PDF report generation.
- Organized vehicle analysis.
- Maintenance documentation.
- Email-based report sharing.

## 9. Alerts and Notifications

**Description:**

The alert mechanism informs users about potentially abnormal vehicle and fuel-related conditions.

**How It Works:**
- Monitors predefined conditions.
- Identifies suspicious fuel drops and abnormal readings.
- Generates alerts when specified conditions are satisfied.
- Displays important warnings on the dashboard.

**Special Features:**
- Automated alert generation.
- Fuel anomaly notifications.
- Smoke threshold alerts.
- Improved monitoring awareness.

## 10. Overall System Output

**Description:**

The final output combines the monitoring and analytical capabilities of AutoForenX into a single vehicle analysis platform.

**Key Capabilities:**
- Vehicle performance monitoring.
- Mileage and fuel consumption analysis.
- Machine learning-based fuel spam detection.
- Fuel leakage suspicion analysis.
- Smoke condition monitoring.
- Manufacturer comparison.
- Automated PDF reporting.

### Technologies and Tools Used

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | SQLite |
| Machine Learning | Scikit-learn |
| Prediction Algorithm | Logistic Regression |
| Development | VS Code, Jupyter Notebook, Google Colab |
| Model Storage | Pickle |
| PDF Generation | ReportLab |

AutoForenX integrates web technologies, machine learning, vehicle monitoring, and automated reporting to provide an intelligent platform for analysing vehicle and fuel-related behaviour.
