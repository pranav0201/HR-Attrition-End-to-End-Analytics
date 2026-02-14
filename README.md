# HR Attrition End-to-End Analytics Project  
(SQL • Python • Power BI)

## Project Overview
This project demonstrates an end-to-end data analytics pipeline to analyze employee attrition and workforce trends using SQL, Python, and Power BI. The objective is to identify key attrition drivers, validate data accuracy, and present insights through an executive-level dashboard to support management decision-making.

---

## Tools & Technologies
- **SQL (MySQL):** Data storage, querying, and workforce analysis  
- **Python (Pandas, NumPy):** Data cleaning, validation, and transformation  
- **Power BI:** Interactive executive dashboard and KPI reporting  

---

## Project Structure

HR-Attrition-End-to-End-Analytics/
│
├── data/
│ ├── raw/
│ │ └── hr_attrition.csv
│ └── processed/
│ └── employee_attrition_clean.csv
│
├── python/
│ └── 01_clean_validate.py
│
├── sql/
│ ├── create_tables.sql
│ └── views_and_kpis.sql
│
├── powerbi/
│ └── HR_Attrition_Executive_Dashboard.pbix
│
├── docs/
│ └── validation_report.json
│
└── README.md


---

## End-to-End Analytics Pipeline

### 1 Data Extraction (SQL)
- Created relational schema for HR attrition data.
- Loaded structured employee data into MySQL.
- Built analytical views and KPI queries to analyze:
  - Overall attrition rate
  - Attrition by department and job role
  - Workforce trends and patterns

### 2 Data Validation & Transformation (Python)
- Implemented structured data quality checks:
  - Duplicate employee ID detection
  - Null value checks on critical fields
  - Range validation (age, income, tenure)
  - Category integrity checks
- Created rule-based risk indicators:
  - Overtime + low job satisfaction
  - Promotion stagnation + low satisfaction
- Generated clean, reporting-ready dataset for visualization.

### 3 Data Visualization (Power BI)
- Designed a two-page executive dashboard:
  - **Executive Overview:** KPIs and key attrition drivers
  - **Workforce Risk & Segmentation:** Risk exposure and validation
- Implemented interactive slicers for drill-down analysis by:
  - Department
  - Job role
  - Gender
  - Overtime

---

## Key KPIs Tracked
- Total Employees  
- Attrition Rate & Retention Rate  
- Average Monthly Income  
- Average Tenure  
- High-Risk Employee Count  

---

## Key Insights
- Overall attrition rate is ~16%, with Sales showing the highest attrition.
- Sales Representatives and Laboratory Technicians exhibit elevated attrition levels.
- Overtime combined with low job satisfaction is strongly associated with higher attrition.
- Lower income bands show comparatively higher attrition trends.
- Rule-based risk indicators effectively highlight workforce segments requiring attention.

---

## Business Value
This project simulates a real-world HR analytics use case by:
- Ensuring data accuracy through validation checks
- Identifying workforce risk segments early
- Providing management with actionable insights via dashboards

---

## Notes
- Risk indicators are rule-based (not predictive models).
- Dataset used: IBM HR Employee Attrition Dataset (Kaggle).
- Project is designed from a fresher’s perspective with industry-relevant practices.
