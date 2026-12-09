# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

## Project Title: Sales Performance Dashboard

**Project Domain:** Data Analytics / Business Intelligence  
**Project Level:** B.Tech 2nd Year  
**Version:** 1.0

---

# 1. Introduction

## 1.1 Purpose

The purpose of this project is to develop a Sales Performance Dashboard that analyzes sales data and presents useful business insights through interactive visualizations. The system will help users understand sales revenue, profit, product performance, regional performance and monthly sales trends.

## 1.2 Project Scope

The project will generate a synthetic sales dataset, clean and process the data using Python, store structured data in SQLite and develop interactive dashboards using Power BI and Streamlit.

The system will calculate important sales KPIs and provide visual reports to support business decision-making.

## 1.3 Intended Users

- Students: To understand practical data analytics concepts.
- Business Analysts: To analyze sales performance.
- Sales Managers: To monitor revenue and profit.
- Management: To understand business performance through reports.

# 2. Overall Description

## 2.1 Product Perspective

The Sales Performance Dashboard is a data analytics project that follows a structured workflow:

1. Generate synthetic sales data using Python.
2. Inspect and clean the data using Python and Excel.
3. Store structured data in a SQLite database.
4. Perform data analysis using SQL and Python.
5. Create KPIs and charts.
6. Develop interactive dashboards using Power BI and Streamlit.

## 2.2 Assumptions

- The project will use a synthetic sales dataset.
- The dataset will contain at least 1,000 sales records.
- Each sales record will contain valid information after cleaning.
- The sales dataset will include products, customers, regions, dates, quantities, discounts and profit.
- Users will have basic computer knowledge.
- The dashboard will use the cleaned dataset for analysis.

## 2.3 Constraints

- The project is developed for academic purposes.
- No real company sales data will be used.
- Python and Pandas will be used for data processing.
- SQLite will be used for database management.
- Power BI Desktop will be used for dashboard development.
- Dashboard results will depend on the quality of the available dataset.
- Real-time data integration is not included.

# 3. Functional Requirements

Functional requirements describe what the system must do.

| ID | Requirement | Priority |
|---|---|---|
| FR1 | The system shall generate a synthetic sales dataset containing at least 1,000 records. | High |
| FR2 | The system shall identify and handle missing, duplicate and invalid values using Python. | High |
| FR3 | The system shall maintain a data dictionary describing dataset columns. | Medium |
| FR4 | The system shall store cleaned sales data in a SQLite database using a star schema. | High |
| FR5 | The system shall execute SQL queries to analyze sales, profit, products and regions. | High |
| FR6 | The system shall calculate Total Sales, Total Profit, Total Orders, Average Order Value, Profit Margin and Quantity Sold. | High |
| FR7 | The system shall display monthly sales and profit trends. | High |
| FR8 | The system shall compare sales and profit across different regions. | High |
| FR9 | The system shall identify top-performing products and product categories. | High |
| FR10 | The Power BI dashboard shall provide interactive filters and slicers. | High |
| FR11 | The Streamlit application shall display sales KPIs and charts. | Medium |
| FR12 | The system shall provide visual reports to help users identify poor-performing products and regions. | High |

# 4. Non-Functional Requirements

Non-functional requirements describe how well the system should perform.

| ID | Requirement | Measurement |
|---|---|---|
| NFR1 | Performance | Dashboard visuals should load within 5 seconds on the target test dataset and computer. |
| NFR2 | Data Accuracy | KPI values must match independently calculated results from the cleaned dataset. |
| NFR3 | Reliability | The data cleaning and database loading scripts should complete successfully on valid input files. |
| NFR4 | Usability | Users should be able to access the main KPIs and filters without technical knowledge. |
| NFR5 | Maintainability | Python code should be organized into separate files for generation, cleaning and analysis. |
| NFR6 | Data Integrity | Primary keys, foreign keys and database constraints should prevent invalid database relationships and values. |
| NFR7 | Compatibility | The project should run on a Windows computer with the required software installed. |
| NFR8 | Reproducibility | Running the synthetic data generation script with the same fixed seed should produce the same dataset. |

# 5. Data Requirements

## 5.1 Data Source

The project will use a synthetic sales dataset generated using Python.

## 5.2 Dataset Fields

The dataset will include the following information:

| Field | Description |
|---|---|
| Order ID | Unique identifier for each order |
| Order Date | Date of the sales transaction |
| Customer ID | Unique customer identifier |
| Product ID | Unique product identifier |
| Product Name | Name of the product |
| Category | Product category |
| Region | Sales region |
| Quantity | Number of products sold |
| Unit Price | Price per product |
| Sales | Total sales amount |
| Discount | Discount applied to the sale |
| Profit | Profit earned from the sale |

## 5.3 Data Quality Requirements

- Missing values must be identified and handled.
- Duplicate records must be identified.
- Invalid dates and numerical values must be checked.
- Inconsistent text values must be standardized.
- Data cleaning actions must be recorded in a data quality log.
- Original raw data must be preserved.

## 5.4 Database Requirements

- SQLite will be used as the database.
- The database will follow a star schema.
- Primary keys and foreign keys will maintain relationships.
- Data will be stored in fact and dimension tables.

# 6. Acceptance Criteria

The project will be considered successful when:

1. A synthetic dataset containing at least 1,000 sales records has been generated.
2. Missing, duplicate and invalid data have been identified and handled.
3. A data dictionary and data quality log have been created.
4. A SQLite database with a star schema has been implemented successfully.
5. SQL queries produce correct results for the five business questions.
6. All six required KPIs are calculated correctly.
7. Monthly, regional, category and problem-area charts are generated.
8. A Jupyter Notebook documents the analysis and findings.
9. A Power BI dashboard with three report pages is completed.
10. A Streamlit dashboard displays interactive KPIs and charts.
11. Final project documentation and reports are ready for submission.

---

# End of Software Requirements Specification
