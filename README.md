# Online Retail Sales Performance and Customer Value Analytics

## Project Overview
This project analyses the UCI Online Retail dataset to understand historical sales performance, customer value, product performance and geographical markets.

## Business Questions
1. How does revenue change over time?
2. Which products contribute most to revenue?
3. Which countries generate the highest revenue?
4. Who are the most valuable customers?
5. How do weekday and weekend transaction values differ?

## Key Findings
- Weekday average transaction value: £553.32.
- Weekend average transaction value: £366.06.
- Mann–Whitney U test found a statistically significant difference between weekday and weekend transaction value distributions (p < 0.001).
- RFM analysis identified Champions, Loyal Customers, Recent Customers and At Risk customers.

## Tools
Python, pandas, NumPy, Matplotlib, Seaborn, SciPy, SQLite, SQL, Excel, Looker Studio and GitHub.

## Repository Structure
- data/: raw and processed datasets
- notebooks/: cleaning, EDA and analysis notebooks
- src/: reusable Python cleaning script
- sql/: SQL queries
- reports/: executive summary, dashboard data, workbook and slides

## How to Run
1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Download Online Retail.xlsx from UCI.
4. Place it in data/raw/.
5. Run notebooks in order: 01_cleaning, 02_eda and 03_analysis.

## Dashboard
https://datastudio.google.com/reporting/d7edcfe4-6f60-4daa-8dfe-b424f9a1c744

## Limitations
The dataset is historical and represents a UK-based retailer. It contains no operating cost information, so profitability cannot be calculated. The analysis is descriptive, not predictive.

## Dataset Attribution
Chen, D. (2015). Online Retail [Dataset]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5BW33

Licence: CC BY 4.0.

## Author
Lewis Somoni
PLP Data Analytics Capstone Project
