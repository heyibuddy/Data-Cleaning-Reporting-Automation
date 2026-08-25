# Data Cleaning & Reporting Automation

An end-to-end Python automation project that cleans raw sales data, handles data-quality issues, creates analytical summaries, generates visualizations, and produces an automated executive PDF report.

## Project Overview

This project demonstrates how repetitive data-cleaning and reporting tasks can be converted into a reusable automated workflow.

### Workflow

Raw CSV → Data Cleaning → Duplicate Removal → Missing Value Handling → Text Standardization → Feature Engineering → Summary Analysis → Matplotlib Visualization → Automated PDF Report → Power BI / Excel Refresh

## Key Features

- Import raw sales data from CSV
- Detect and remove duplicate records
- Handle missing numeric values using median imputation
- Standardize inconsistent text values
- Create a `Total_Revenue` feature
- Generate category-level analytical summaries
- Create automated Matplotlib charts
- Generate an executive PDF report using ReportLab
- Export cleaned data for Power BI and Excel
- Support a repeatable refresh-based reporting workflow

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- ReportLab
- Microsoft Power BI
- Microsoft Excel / Power Query
- GitHub

## Project Structure

```text
Data_Cleaning_Reporting_Automation/
│
├── raw_sales_data.csv
├── automation_script.py
├── cleaned_sales_data.csv
├── sales_summary_report.csv
├── Executive_Sales_Report.pdf
├── revenue_chart.png
├── requirements.txt
└── README.md
```

The generated output files appear after running the Python pipeline.

## Data Cleaning Process

### 1. Duplicate Removal
Duplicate transaction rows are identified and removed.

### 2. Missing Values
Missing `Units_Sold` and `Unit_Price` values are filled using the median of their respective columns.

### 3. Text Standardization
Product categories and regions are cleaned by:

- Removing unnecessary spaces
- Standardizing capitalization
- Replacing unknown values
- Handling missing categorical values

### 4. Feature Engineering

The pipeline creates:

`Total_Revenue = Units_Sold × Unit_Price`

## Reporting Outputs

The automation generates:

- `cleaned_sales_data.csv` — cleaned master dataset
- `sales_summary_report.csv` — category-level analytical summary
- `revenue_chart.png` — automated revenue visualization
- `Executive_Sales_Report.pdf` — executive performance report

## Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Or:

```bash
pip install pandas numpy matplotlib reportlab
```

## Run the Project

Open the project folder in VS Code, Command Prompt, or PowerShell and run:

```bash
python automation_script.py
```

After successful execution, the output files will be generated in the same folder.

## Power BI Integration

1. Open Power BI Desktop.
2. Select **Get Data → Text/CSV**.
3. Select `cleaned_sales_data.csv`.
4. Build KPI cards, charts, filters, and slicers.
5. When the Python pipeline is run again, refresh the Power BI dataset.

This creates a simple refresh-based workflow:

Python → Cleaned CSV → Power BI → Refresh → Updated Dashboard

## Excel Integration

1. Open Excel.
2. Select **Data → From Text/CSV**.
3. Import `cleaned_sales_data.csv`.
4. Load the data through Power Query.
5. Create PivotTables and charts.
6. Refresh the query whenever the Python pipeline generates new data.

## Business KPIs

The project can be extended to monitor:

- Total Revenue
- Total Units Sold
- Average Unit Price
- Transaction Count
- Revenue by Product Category
- Revenue by Region
- Category contribution
- Sales trends

## Learning Outcomes

This project demonstrates practical knowledge of:

- Data preprocessing
- Data quality management
- Missing-value treatment
- Duplicate detection
- Feature engineering
- Python automation
- Exploratory reporting
- Data visualization
- Automated document generation
- Power BI / Excel integration
- Reproducible analytics workflows

## Future Enhancements

Possible next steps:

- Add automated email delivery
- Add Excel dashboard generation
- Add Power BI Service refresh
- Add logging and exception handling
- Add data-quality validation rules
- Add scheduled execution using Windows Task Scheduler
- Add revenue and regional trend analysis
- Connect directly to SQL databases

## Author

**Abhishek Tanwar**

Data Analyst | Python | SQL | Power BI | Excel | Data Visualization
