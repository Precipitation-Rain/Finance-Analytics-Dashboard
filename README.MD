# 💰 FinSight — Finance Analytics Dashboard

A complete end-to-end financial analytics platform built on 50,069 bank transactions and 5,000 customers — featuring 8 interactive Power BI pages covering executive KPIs, transaction intelligence, RFM customer segmentation, failure analysis, and channel performance, with drill-through investigation on every major page.

![PowerBI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Banking%20%26%20Finance-darkgreen?style=flat)
![Pages](https://img.shields.io/badge/Dashboard-8%20Pages-blue?style=flat)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange?style=flat)

---

## 📹 Dashboard Demo

<a href="YOUR_YOUTUBE_LINK_HERE">
  <img src="https://img.shields.io/badge/▶%20Watch%20Full%20Demo-Check%20it%20out-FF0000?style=for-the-badge&logo=youtube&logoColor=white"/>
</a>

---

## 📌 Project Overview

FinSight is a multi-layer financial analytics platform that answers the core questions every banking analytics team tracks — who are the most valuable customers, where is the business losing money, which channels are underperforming, and what does every individual transaction look like under the hood.

**Platform architecture:**

```
Business Requirements → Python RFM Engine → 8-Page Power BI Dashboard → Python ML Model (Coming Soon)
```

---

## 🗺️ Dashboard — 8 Pages

| # | Page | Purpose | Type |
|---|---|---|---|
| 1 | Overview Analysis | Executive KPIs + Dynamic Metrics | Main |
| 2 | Transactions | Drill-through transaction detail | Drill-Through |
| 3 | RFM Customer Intelligence | Customer segmentation by value | Main |
| 4 | RFM Detail | Individual customer-level drill-down | Drill-Through |
| 5 | Failure Analysis | Transaction failure intelligence | Main |
| 6 | Failure Detail | Individual failed transaction drill-down | Drill-Through |
| 7 | Channel Intelligence | Channel performance and comparison | Main |
| 8 | Channel Details | Individual channel transaction drill-down | Drill-Through |

---

## 📊 Page 1 — Overview Analysis

**KPIs (5 cards with YoY comparison):**
Total Amount · Total Transactions · Avg Transaction Value · Total Fees · Total Tax

All KPIs include YoY growth % — Total Amount +43.00% vs previous year, Total Transactions +42.71%, Total Fees +44.02%.

**Dynamic Metric Selector:** A slicer allows switching the entire page between Total Amount / Total Fees / Total Tax — all 6 charts update simultaneously.

**Charts:** Total Tax by Month (area) · Total Tax by Transaction Status (donut) · Total Tax by Customer Segment (bar) · Total Tax by State (bar) · Transaction Type Analysis matrix (Amount, Fees, Tax, Count per type) · Total Tax by Gender (donut)

---

## 📋 Page 2 — Transactions (Drill-Through)

Accessible by right-clicking any chart on Page 1 → Drill Through → Transactions.

**KPIs:** Same 5 KPIs with YoY comparison, automatically filtered to drilled selection.

**Table columns:** Transaction ID · Date · Transaction Type · Total Amount · Total Fees · Total Tax · Customer Segment · Gender · State · Customer Name

**Slicers:** Transaction Status · Transaction Type · Customer Segment

---

## 🧠 Page 3 — RFM Customer Intelligence

> *"Who are your most valuable customers?"*

**What is RFM?** Each customer scored 1–4 on Recency (how recently they transacted), Frequency (how often), and Monetary (total spend). Combined score (max 12) assigns a segment.

**KPIs:** Total Customers: 3,978 · Inactive: 1,022 · Champions: 1,132 · At Risk: 781 · Avg Champion Spend: ₹1,78,460

**Segmentation Results:**

| Segment | Customers | Share | Avg Spend |
|---|---|---|---|
| Champion | 1,132 | 28.5% | ₹1,78,460 |
| Loyal | 902 | 22.7% | ₹1,03,293 |
| Potential Loyalist | 802 | 20.2% | ₹67,091 |
| At Risk | 781 | 19.6% | ₹42,509 |
| Dormant | 361 | 9.1% | ₹20,590 |

**Key Findings:**
- Champions spend **8.7× more** than Dormant customers
- Champion avg recency: 42 days vs Dormant: 448 days — scoring validated
- Retail produces 596 Champions; Wealth only 50 — highest income segment is underengaged
- 1,022 customers (20.4%) never completed a successful transaction

**Charts:** Customers by Segment (donut) · Customers by Transaction Count (column) · Avg Recency by Segment (bar) · RFM Segment × Customer Segment (matrix) · Avg Spend by Segment (bar) · RFM Score Distribution (column)

**How it was built:** Python script (`rfm_analysis.py`) running on successful transactions only (42,921 of 50,069). Quartile binning via `pd.qcut`. Output (`rfm_segments.csv`) loaded as a self-contained third table in Power BI.

---

## 👤 Page 4 — RFM Detail (Drill-Through)

Accessible by right-clicking any chart on Page 3 → Drill Through → RFM Detail.

**KPIs:** Total Customers · Inactive Customers · Champion Customers · At Risk Customers · Avg Champion Spend (filtered to drilled selection)

**Table columns:** Transaction Date · Transaction Type · Customer Name · Channel · Amount · Fee · RFM Score · Is Fraud · Segment · Gender · State · Risk Score · Category

**Slicers:** Transaction Status · Transaction Type · Year

---

## ⚠️ Page 5 — Failure Analysis

> *"Where is the business losing money and why?"*

**KPIs:** Total Failed: 5,096 · Failed Amount: ₹47.46M · Failure Rate: 10.19% · Fraud Transactions: 630 · Fraud Amount: ₹5.97M

**Charts:**

| Chart | Key Finding |
|---|---|
| Failure Rate by Transaction Type | Interest Credit 10.81% — bank's own auto-credit system failing |
| Failure Rate by Channel | ATM 10.86% worst, Net Banking 9.59% most reliable |
| Total Failed Amount by Month | Seasonal spike in April-May period |
| Failure Rate by Customer Segment | Retail 10.39% highest, Wealth 9.27% lowest |
| Avg Risk Score by Transaction Status | Failed: 36.21, Pending: 36.14, Success: 36.07 — nearly identical |
| Fraud vs Genuine Failure | 98.78% genuine failures, only 1.22% fraud |

**Notable data insight:** Risk score is almost identical across all transaction statuses — the risk scoring model does not predict failure. Called out explicitly as a data quality finding.

---

## 🔍 Page 6 — Failure Detail (Drill-Through)

Accessible by right-clicking any chart on Page 5 → Drill Through → Failure Detail.

**KPIs:** Total Failed Transactions · Total Failed Amount · Fraud Transactions · Fraud Amount (all filtered to drilled selection)

**Table columns:** Transaction ID · Date · Transaction Type · Customer ID · Channel · Amount · Fee · Is Fraud · Gender · State · Risk Score · Category

**Slicers:** Is Fraud · Transaction Status · Transaction Type

---

## 📡 Page 7 — Channel Intelligence

> *"Which channels drive value and which need fixing?"*

**KPIs:** Total Amount: ₹455.53M · Total Transactions: 50K · Avg Transaction Value: ₹9.11K · Most Reliable Channel: Net Banking · Highest Failure Channel: ATM

**Charts:**

| Chart | Type | Key Finding |
|---|---|---|
| Transaction Volume by Channel | Donut | All 7 channels roughly equal (~14% each) |
| Avg Transaction Value by Channel | Bar | Mobile App & UPI ₹9.2K highest |
| Avg Spend: Customer Segment × Channel | Matrix | Wealth via UPI has highest avg spend |
| Channel Usage Trend by Month | Line (7 channels) | All channels declining mid-year, recovering Q4 |
| Transaction Type × Channel | Matrix | Loan EMI highest volume across all channels |
| Failure Rate by Channel | Bar | ATM 10.86% → Net Banking 9.59% |

**Slicers:** Year · Channel · Customer Segment

---

## 📋 Page 8 — Channel Details (Drill-Through)

Accessible by right-clicking any channel on Page 7 → Drill Through → Channel Details.

**KPIs:** Total Amount · Total Transactions · Avg Transaction Value (all filtered to selected channel)

**Table columns:** Transaction ID · Date · Transaction Type · Customer ID · Channel · Amount · Fee · Is Fraud · Gender · State · Risk Score · Category

**Slicers:** Is Fraud · Transaction Status · Transaction Type

---

## 🐍 Part 2 — Python Deep EDA

> 🔨 **Dropping Soon**

Deep statistical analysis on the same dataset — outlier detection, correlation analysis, distribution study per transaction type, and feature engineering pipeline feeding into Part 3.

**Notebook:** `Finance.ipynb`

---

## 🤖 Part 3 — Churn Prediction Model

> 🔨 **Dropping Soon**

ML model predicting which customers are at risk of becoming inactive. Built on RFM-engineered features using XGBoost, evaluated on precision/recall/AUC, deployed as a Streamlit app.

---

## 🛠️ Tech Stack

| Layer | Tools |
|---|---|
| Data Preparation | Python · Pandas · NumPy |
| RFM Segmentation | Python · Pandas (`rfm_analysis.py`) |
| Dashboard | Power BI Desktop |
| Data | CSV — customers (5K) · transactions (50K) · rfm_segments (3.9K) |
| Business Requirements | Microsoft Word |

---

## 📁 Project Structure

```
Finance-Analytics-Project/
│
├── Finance Analytics Dashboard.pbix   # 8-page Power BI dashboard
├── Finance.ipynb                       # Python EDA (Part 2 — dropping soon)
├── rfm_analysis.py                     # RFM scoring pipeline
├── Business Requirements.docx          # Formal requirements document
├── customers.csv                       # 5,000 customer records
├── finance_transactions.csv            # 50,069 transactions (Jan 2023–Dec 2025)
├── rfm_segments.csv                    # 3,978 RFM-scored customers
└── Images/                             # Dashboard screenshots
```

---

## 🗃️ Dataset

**customers.csv** — 5,000 records
`customer_id · name · gender · DOB · city · state · occupation · customer_segment · annual_income`

**finance_transactions.csv** — 50,069 records · Jan 2023 – Dec 2025
`transaction_id · date · account_id · customer_id · type · channel · merchant_category · amount · fee · tax · status · is_fraud · risk_score`

**Transaction Types (10):** Bill Payment · Card Payment · Deposit · Fee Charge · Interest Credit · Investment · Loan EMI · Refund · Transfer · Withdrawal

**Channels (7):** Branch · UPI · ATM · Net Banking · POS · Auto Debit · Mobile App

---

## 🚀 How to Run

**Power BI Dashboard:**
1. Download `Finance Analytics Dashboard.pbix`
2. Open in Power BI Desktop (free)
3. If paths break → Transform Data → Source → re-point to CSVs

**Python:**
```bash
git clone https://github.com/Precipitation-Rain/Finance-Analytics-Project.git
cd Finance-Analytics-Project
pip install pandas numpy matplotlib seaborn jupyter
python rfm_analysis.py      # generates rfm_segments.csv
jupyter notebook Finance.ipynb
```

---

## 💡 Why This Project Stands Out

**8-page drill-through system** — Every main analytical page has a corresponding drill-through detail page. One right-click takes you from a KPI to the individual transactions behind it.

**Python → Power BI pipeline** — RFM scores computed in Python, loaded into Power BI as a third table. Two tools working together, not siloed.

**Dynamic metric selector** — Page 1 lets you switch between Total Amount, Fees, and Tax — all 6 charts update simultaneously. One page, three analyses.

**Honest data finding** — Risk score is nearly identical across Success (36.07), Failed (36.21), and Pending (36.14) statuses. The risk model doesn't predict failure. Calling this out is what separates analysis from chart-making.

**Real business questions** — Every page title is a question: "Where is the business losing money?", "Which channels need fixing?", "Who are your most valuable customers?" — not "Dashboard Page 3".

---

## 📬 Author

**Rajvardhan Shewale**

<a href="https://github.com/Precipitation-Rain">
  <img src="https://img.shields.io/badge/GitHub-Precipitation--Rain-181717?style=for-the-badge&logo=github&logoColor=white"/>
</a>
<a href="https://www.linkedin.com/in/rajvardhanshewale/">
  <img src="https://img.shields.io/badge/LinkedIn-Rajvardhan%20Shewale-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/>
</a>
<a href="https://www.kaggle.com/shambhushewale">
  <img src="https://img.shields.io/badge/Kaggle-shambhushewale-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white"/>
</a>
<a href="https://sites.google.com/view/rajvardhanshewale1771/home">
  <img src="https://img.shields.io/badge/Portfolio-Visit%20Site-4285F4?style=for-the-badge&logo=google&logoColor=white"/>
</a>

---

<a href="YOUR_YOUTUBE_LINK_HERE">
  <img src="https://img.shields.io/badge/▶%20Full%20Dashboard%20Demo-Check%20it%20out-FF0000?style=for-the-badge&logo=youtube&logoColor=white"/>
</a>