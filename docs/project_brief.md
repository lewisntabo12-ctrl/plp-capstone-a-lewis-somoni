# Project Brief: Online Retail Sales Performance and Customer Value Analytics

## 1. Project overview

**Track:** A — Retail and E-commerce Performance

**Project title:** Online Retail Sales Performance and Customer Value Analytics

**Dataset:** UCI Online Retail Dataset

**Period covered:** 1 December 2010 – 9 December 2011

**Currency:** British Pound Sterling (GBP)

## 2. Stakeholder

The primary stakeholder is the Commercial and Operations Manager of the online retail business.

The stakeholder needs a clearer understanding of sales performance, product demand, customer purchasing behaviour and opportunities to improve customer retention.

## 3. Business problem

The retailer has a large volume of historical transaction records, but the records have not yet been transformed into a structured analytical report that supports business decisions.

Management needs reliable evidence about revenue trends, product performance, customer value and purchasing patterns.

## 4. Main business question

How can the retailer use historical sales and customer transaction data to understand revenue performance, identify valuable customers and improve commercial decision-making?

## 5. Decisions informed by the analysis

The analysis will support decisions about:

- Which products deserve greater commercial attention.
- Which markets contribute most to sales.
- Which customer segments should receive retention or promotional attention.
- When purchasing activity is strongest.
- Where further investigation or operational improvements may be justified.

## 6. Analytical questions

1. How does revenue change over time, and which periods show the strongest and weakest performance?
2. Which products contribute most to revenue and sales volume?
3. Which countries contribute most to the retailer's revenue?
4. Which customers are most valuable according to Recency, Frequency and Monetary (RFM) analysis?
5. Is there a statistically significant difference in average transaction value between weekdays and weekends?

## 7. Success criteria

The project will be considered successful when:

- The raw dataset is audited and its quality issues are documented.
- A reusable Python cleaning function produces clean data and a cleaning log.
- The cleaned data is stored in a reproducible SQLite database.
- At least five SQL queries answer the analytical questions.
- Structured EDA, a KPI scorecard and customer segmentation are completed.
- At least one appropriate statistical test is conducted and interpreted.
- A Looker Studio dashboard presents the major findings.
- A stakeholder-friendly Excel summary and executive report are produced.
- Another analyst can reproduce the project using the repository instructions.

## 8. Scope and limitations

This project analyses historical transaction records from a UK-based online retailer. It does not represent current retail market conditions or Kenyan retail performance.

Revenue will be calculated from transaction quantity multiplied by unit price. Revenue should not be interpreted as profit because costs and operating expenses are not provided.

Customer identifiers will be pseudonymised in published analytical outputs. Findings will be interpreted in the context of the dataset's historical coverage and data-quality limitations.

## 9. Tools

Python, pandas, NumPy, SQLite, SQL, Matplotlib, Seaborn, SciPy, Excel, Looker Studio and GitHub.