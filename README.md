# E-Commerce Customer Segmentation using RFM Analysis

An end-to-end analytics project that segments the customers of an online retailer by **Recency, Frequency and Monetary value**, using **Python, MySQL and Power BI**.

Customer Segmentation Overview

<img width="1915" height="1078" alt="image" src="https://github.com/user-attachments/assets/f040a3f5-6387-41ec-98d4-ba93b73371b3" />

![Customer Segmentation Overview](images/overview.png)

## Project Report

[📄 View the report (PDF)](Customer_Segmentation.pdf)

## Objective

Not every customer is worth the same effort. This project answers:

- Who are the most valuable customers?
- Who is slipping away, and who is already lost?
- How does revenue change by month and country?
- What action should the business take for each segment?

## Key Results

Period: 1 December 2010 to 9 December 2011

| Total Revenue | Unique Customers | Total Orders | Average Order Value |
|---|---|---|---|
| £8.89M | 4,338 | 18,532 | £479.56 |

| Segment | RFM Score | Customers | Share of Customers | Share of Revenue | Avg. Recency (days) | Avg. Orders | Avg. Spend |
|---|---|---|---|---|---|---|---|
| Champions | 13 to 15 | 929 | 21.4% | 70.1% | 14.52 | 11.78 | £6,705.39 |
| Loyal Customers | 10 to 12 | 1,012 | 23.3% | 15.9% | 43.35 | 3.87 | £1,395.85 |
| Potential Loyalists | 7 to 9 | 1,085 | 25.0% | 9.9% | 85.54 | 2.01 | £809.76 |
| At Risk | 5 to 6 | 765 | 17.6% | 2.9% | 147.04 | 1.23 | £342.65 |
| Lost Customers | 3 to 4 | 547 | 12.6% | 1.2% | 253.69 | 1.01 | £191.24 |

## Insights and Recommendations

- **Champions drive revenue:** 21.4% of customers bring 70.1% of revenue. Reward and retain them.
- **At Risk customers are slipping away:** their last order was 147 days ago on average, against 43 for Loyal Customers. Send win-back offers.
- **Lost customers mostly bought once:** improve the follow-up that leads to a second purchase.
- **Revenue peaked in November 2011** at £1.16M. December 2011 covers only 9 days, so its drop is not a like-for-like decline.
- **The United Kingdom is the main market**, with about 82% of revenue.

## Workflow

```
Raw Excel data → Python cleaning → MySQL → RFM scoring in Python → Power BI dashboard
```

1. **Cleaning:** removed rows without a Customer ID, cancellation invoices, non-positive quantities or prices, and exact duplicates. Added `TotalPrice`.
2. **Storage:** loaded the cleaned data into a MySQL table, `transactions`.
3. **RFM scoring:** scored each customer from 1 to 5 on each measure using ranked quintiles, then added the three scores (3 to 15).
4. **Validation:** checked totals and segment counts with SQL queries.
5. **Visualisation:** built an interactive Power BI dashboard with slicers, navigation buttons and drill-through.

## Dashboard Pages

### Segment Analysis

<img width="1600" height="899" alt="Dashboard(Segment_Analysis)" src="https://github.com/user-attachments/assets/e1886d0f-7697-4761-bb9a-1872b8ba0e32" />

![Segment Analysis](images/segment_analysis.png)

### Revenue Trends

<img width="1600" height="899" alt="Dashboard(Revenue_Trends)" src="https://github.com/user-attachments/assets/403e6ae5-f9ed-40e3-b654-45d7437c2564" />

![Revenue Trends](images/revenue_trends.png)

### Customers

<img width="1600" height="899" alt="Dashboard(Customers)" src="https://github.com/user-attachments/assets/ef621d14-4f30-44b6-aa33-d21c32ad58da" />

![Customers](images/customers.png)

### Customer Detail (drill-through)

<img width="1600" height="899" alt="Dashboard(Customer_Detail)" src="https://github.com/user-attachments/assets/cb6ff3b3-f7b4-4561-86df-5981dbc85345" />

![Customer Detail](images/customer_detail.png)

## Tech Stack

- **Python:** pandas, SQLAlchemy, PyMySQL, openpyxl, python-dotenv
- **Database:** MySQL
- **Visualisation:** Power BI

## Project Structure

```
├── Code/
│   ├── Data_Exploration.py   # Initial checks on the raw data
│   ├── Data_Cleaning.py      # Cleans the 2010-2011 sheet
│   ├── DataBase.py           # Loads cleaned data into MySQL
│   ├── RFM_Scoring.py        # RFM metrics, scores and segments
│   └── file1.py              # Converts Excel files to CSV
├── Dashboard/                # Power BI file (.pbix)
├── Data/                     # Raw, cleaned and scored data
├── MySQL/project.sql         # Validation queries
├── Report/                   # Dashboard report (PDF)
├── images/                   # Images used in this README
├── Screenshots/              # Power BI Desktop screenshots
└── .env.example              # Database settings template
```

## How to Run

**Requirements:** Python 3, MySQL Server and Power BI Desktop.

1. Clone the repository.
   ```bash
   git clone https://github.com/bhavya2515/ecommerce-customer-segmentation-rfm.git
   cd ecommerce-customer-segmentation-rfm
   ```
2. Install the packages.
   ```bash
   pip install pandas openpyxl sqlalchemy pymysql python-dotenv cryptography
   ```
3. Create the database in MySQL.
   ```sql
   CREATE DATABASE ecommerce_db;
   ```
4. Copy `.env.example` to `.env` and enter your MySQL details.
5. Run the scripts from inside the `Data` folder, in this order.
   ```bash
   cd Data
   python ../Code/Data_Cleaning.py
   python ../Code/DataBase.py
   python ../Code/RFM_Scoring.py
   ```
6. Run the queries in `MySQL/project.sql` to validate the results.
7. Open `Dashboard/Customer_Segmentation.pbix` in Power BI Desktop.

## Dataset

Online retail transactions in two yearly sheets (2009-2010 and 2010-2011). The analysis uses the **2010-2011** sheet.

## Limitations

- Cancellation invoices are removed, but the original orders they cancelled remain. This overstates spend for some customers, for example IDs 12346 (£77,183.60) and 16446.
- Non-product lines such as postage and manual adjustments are included in revenue.
- Segments rely on the total score, so different buying patterns can fall in the same group.

## Author
Bhavya Katika
CSE(Data Science) Student
MITS, Madanapalle
GitHub: [@bhavya2515](https://github.com/bhavya2515)
