<div align="center">
# 📊 StorePulse
 
### End-to-End Retail Analytics and Sales Intelligence Dashboard
 
Turning raw retail transactions into clear business insights with **SQL Server**, **Python**, **Power BI** and **Streamlit**.
 
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-Express-CC2927?logo=microsoftsqlserver&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Isolation%20Forest-F7931E?logo=scikitlearn&logoColor=white)
 
</div>
---
 
## 📌 Table of Contents
 
- [About the Project](#-about-the-project)
- [Business Questions](#-business-questions)
- [Tech Stack](#-tech-stack)
- [Project Workflow](#-project-workflow)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Key Findings](#-key-findings)
- [Notes and Limitations](#-notes-and-limitations)
- [Future Improvements](#-future-improvements)
---
 
## 🧭 About the Project
 
**StorePulse** is a complete retail analytics project built on the Superstore dataset. It covers the full journey of data:
 
1. Store the data in a **SQL Server** relational database.
2. Extract, clean and explore it with **Python**.
3. Forecast future sales with **Holt-Winters Exponential Smoothing**.
4. Flag unusual transactions with **Isolation Forest**.
5. Present everything in a **Power BI** report and an interactive **Streamlit** web app.
---
 
## ❓ Business Questions
 
- How are sales and profit performing over time?
- Which products make the most profit, and which ones lose money?
- Which customer segments and customers bring in the most revenue?
- Which regions perform best in sales and profit?
- What could sales look like over the next three months?
- Which transactions show unusual sales, profit, discount or quantity patterns?
---
 
## 🛠 Tech Stack
 
| Technology | Purpose |
|---|---|
| SQL Server Express | Relational data storage and querying |
| pyodbc | Connecting Python to SQL Server |
| Pandas, NumPy | Data cleaning and manipulation |
| Matplotlib, Seaborn | Exploratory data analysis charts |
| Statsmodels | Holt-Winters sales forecasting |
| Scikit-learn | Isolation Forest anomaly detection |
| Plotly | Interactive charts in the app |
| Streamlit | Interactive analytics web app |
| Power BI | Multi-page business intelligence report |
| Jupyter, VS Code | Development environment |
 
---
 
## 🔄 Project Workflow
 
```text
Superstore Excel dataset
        |
        v
Data cleaning (notebook)  -->  SQL Server database (5 related tables)
                                        |
                                        v
                          src/extract_data.py  -->  data/raw/*.csv
                                        |
                                        v
                 EDA  -->  Sales Forecasting  -->  Anomaly Detection
                                        |
                                        v
                       data/processed/ and data/exports/
                                        |
                        +---------------+---------------+
                        v                               v
                 Streamlit app (app.py)        Power BI (StorePulse.pbix)
```
 
---
 
## ✨ Features
 
### 1. SQL Data Management
Data is organised into five related tables connected with primary and foreign keys:
 
`Orders` | `Customers` | `Products` | `Regions` | `Returns`
 
The script `src/extract_data.py` pulls every table from SQL Server and saves it as a CSV in `data/raw/`.
 
### 2. Exploratory Data Analysis
- Data quality audit: missing values, duplicates, data types
- Business rule checks: invalid values, date consistency, duplicate keys
- Detection and separation of future-dated orders
- Sales, profit, product, segment and regional analysis
### 3. Sales Forecasting
A **Holt-Winters Exponential Smoothing** model with additive trend and seasonality forecasts monthly sales. It was tested on the last six months of data and compared with a seasonal naive baseline (same month, last year).
 
| Metric | Holt-Winters | Seasonal Naive |
|---|---:|---:|
| MAE | **14,356.70** | 18,899.96 |
| MAPE | **19.19%** | 25.76% |
 
The model then forecasts the next three months (December 2026 to February 2027), saved in `data/exports/sales_forecast.csv`.
 
### 4. Anomaly Detection
An **Isolation Forest** model flags unusual transactions using four features: Sales, Profit, Discount and Quantity. The contamination setting is 5%. Flagged rows are saved in `data/exports/anomalous_transactions.csv` for review.
 
### 5. Power BI Report
Three report pages in `StorePulse.pbix`:
1. **Executive Overview:** sales, profit, orders, profit margin, monthly trends, category performance
2. **Product and Profitability:** top profitable products and loss-making products
3. **Customer and Regional Insights:** segments, top customers, regional performance, returns
### 6. Streamlit App
A six-page interactive dashboard with KPI cards, Plotly charts and a CSV download for flagged transactions:
 
Executive Overview | Product Analysis | Customer Analysis | Regional Analysis | Sales Forecast | Anomaly Detection
 
---
 
## 📸 Screenshots
 
### Streamlit App
 
| Executive Overview | Product Analysis |
|---|---|
| ![Executive Overview](screenshots/streamlit/1-executive-overview.jpg) | ![Product Analysis](screenshots/streamlit/2-product-analysis.jpg) |
 
| Customer Analysis | Regional Analysis |
|---|---|
| ![Customer Analysis](screenshots/streamlit/3-customer-analysis.jpg) | ![Regional Analysis](screenshots/streamlit/4-regional-analysis.jpg) |
 
| Sales Forecast | Anomaly Detection |
|---|---|
| ![Sales Forecast](screenshots/streamlit/5-sales-forecast.jpg) | ![Anomaly Detection](screenshots/streamlit/6-anomaly-detection.jpg) |
 
### Power BI Report
 
| Executive Overview | Product Analysis | Customer and Regional |
|---|---|---|
| ![Power BI Executive](screenshots/powerbi/powerbi-executive-overview.png) | ![Power BI Product](screenshots/powerbi/powerbi-product-analysis.png) | ![Power BI Customer](screenshots/powerbi/powerbi-customer-regional.png) |
 
### Analysis and Models
 
| EDA Overview | Forecast Evaluation | Anomaly Detection |
|---|---|---|
| ![EDA](screenshots/eda/eda-overview.png.jpg) | ![Forecast](screenshots/forecasting/forecast-evaluation.png) | ![Anomalies](screenshots/anomaly-detection/anomaly-detection.png) |
 
### SQL Server
 
| Database | Query Results |
|---|---|
| ![SQL Database](screenshots/sql/sql-database.jpg) | ![SQL Results](screenshots/sql/sql-query-results.jpg) |
 
---
 
## 📁 Project Structure
 
```text
StorePulse/
├── app.py                          # Streamlit dashboard
├── StorePulse.pbix                 # Power BI report
├── superstore_dataset.xlsx         # Original source dataset
├── requirements.txt
├── README.md
├── src/
│   ├── database.py                 # SQL Server connection
│   └── extract_data.py             # Exports SQL tables to CSV
├── notebooks/
│   ├── superstore_data_cleaning.ipynb
│   ├── 01_EDA.ipynb
│   ├── 02_Sales_Forecasting.ipynb
│   └── 03_Anomaly_Detection.ipynb
├── data/
│   ├── raw/                        # Tables extracted from SQL Server
│   │   ├── orders.csv
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   ├── regions.csv
│   │   └── returns.csv
│   ├── processed/
│   │   ├── orders_historical.csv
│   │   └── orders_future.csv
│   ├── exports/
│   │   ├── sales_forecast.csv
│   │   └── anomalous_transactions.csv
│   ├── orders_cleaned.csv
│   ├── people_cleaned.csv
│   ├── people_import.csv
│   └── returns_cleaned.csv
└── screenshots/
    ├── streamlit/
    ├── powerbi/
    ├── eda/
    ├── forecasting/
    ├── anomaly-detection/
    └── sql/
```
 
---
 
## 🚀 Getting Started
 
### Prerequisites
- Python 3.13 (or a compatible version)
- SQL Server Express with **ODBC Driver 18 for SQL Server** (only needed to re-extract data)
- Power BI Desktop (only needed to open the `.pbix` report)
### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/StorePulse.git
cd StorePulse
```
 
### 2. Create and activate a virtual environment
Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```
 
### 3. Install dependencies
```bash
pip install -r requirements.txt
```
 
### 4. Run the Streamlit app
The CSV files the app needs are already included, so you can run it straight away:
```bash
python -m streamlit run app.py
```
Then open **http://localhost:8501** in your browser.
 
### 5. (Optional) Re-extract data from SQL Server
Update the server and database names in `src/database.py` if needed, then run from the project root:
```bash
python src/extract_data.py
```
 
### 6. (Optional) Run the notebooks
Open the `notebooks/` folder in Jupyter or VS Code and run them in this order:
1. `superstore_data_cleaning.ipynb`
2. `01_EDA.ipynb`
3. `02_Sales_Forecasting.ipynb`
4. `03_Anomaly_Detection.ipynb`
---
 
## 💡 Key Findings
 
- The **West** region recorded the highest sales and profit of all four regions.
- The **Consumer** segment brought in the highest sales of all customer segments.
- **303 products** were loss-making.
- The **10 worst products** caused about **38.78%** of all losses from loss-making products.
- Holt-Winters beat the seasonal naive baseline on the six-month test period, with lower MAE and MAPE.
> These findings describe this dataset and may change if the data is updated.
 
---
 
## ⚠️ Notes and Limitations
 
- Forecast accuracy is measured on one historical test period and does not guarantee future results.
- November 2026 may be a partial month, which can affect the latest trend.
- Isolation Forest finds statistical outliers. A flagged transaction is not automatically fraud or an error, so it needs human review.
- The 5% contamination value is a modelling choice, not a measured fraud rate.
- Keep database credentials out of source control. Use environment variables or a local config file listed in `.gitignore`.
---
 
## 🔮 Future Improvements
 
- Automate data refresh and model runs
- Add scheduled reports and alerts for unusual transactions
- Track forecast accuracy as new sales data arrives
- Deploy the Streamlit app online
- Add tests and data quality checks to the pipeline