# ============================================================
# RFM Customer Segmentation — Finance Analytics Project
# Author: Rajvardhan Shewale
# Dataset: finance_transactions.csv + customers.csv
# ============================================================

import pandas as pd
import numpy as np
import sys
import warnings
warnings.filterwarnings('ignore')
sys.stdout.reconfigure(encoding='utf-8')  # lets the rupee sign print on Windows

# ============================================================
# STEP 1 — LOAD DATA
# ============================================================

transactions = pd.read_csv('finance_transactions.csv')
customers    = pd.read_csv('customers.csv')

print(f"Transactions loaded : {transactions.shape}")
print(f"Customers loaded    : {customers.shape}")


# ============================================================
# STEP 2 — DATA CLEANING
# ============================================================

# --- Strip whitespace from all string columns (channel had leading spaces)
str_cols = transactions.select_dtypes(include='object').columns
transactions[str_cols] = transactions[str_cols].apply(lambda x: x.str.strip())

str_cols_c = customers.select_dtypes(include='object').columns
customers[str_cols_c] = customers[str_cols_c].apply(lambda x: x.str.strip())

# --- Parse dates (format is DD-MM-YYYY)
transactions['transaction_date'] = pd.to_datetime(
    transactions['transaction_date'], dayfirst=True
)

# --- Fill 24 missing fee_amount values with 0
transactions['fee_amount'] = transactions['fee_amount'].fillna(0)

# --- Remove negative amounts (refunds distort Monetary score)
transactions = transactions[transactions['amount'] > 0]

print(f"\nAfter cleaning : {transactions.shape[0]} rows remain")
print(f"Date range     : {transactions['transaction_date'].min().date()} "
      f"to {transactions['transaction_date'].max().date()}")


# ============================================================
# STEP 3 — FILTER TO SUCCESSFUL TRANSACTIONS ONLY
# RFM should only measure real completed transactions
# ============================================================

successful = transactions[transactions['transaction_status'] == 'Success'].copy()

print(f"\nSuccessful transactions : {successful.shape[0]}")
print(f"Failed/Pending excluded : {transactions.shape[0] - successful.shape[0]}")


# ============================================================
# STEP 4 — CALCULATE R, F, M PER CUSTOMER
# ============================================================

# Reference date = day after last transaction in dataset
reference_date = successful['transaction_date'].max() + pd.Timedelta(days=1)
print(f"\nReference date for Recency : {reference_date.date()}")

rfm = successful.groupby('customer_id').agg(
    last_transaction = ('transaction_date', 'max'),
    frequency        = ('transaction_id',   'count'),
    monetary         = ('amount',           'sum')
).reset_index()

# Recency = days since last transaction (lower = more recent = better)
rfm['recency'] = (reference_date - rfm['last_transaction']).dt.days

rfm = rfm.drop(columns=['last_transaction'])

print(f"\nRFM base table shape : {rfm.shape}")
print(f"\nRFM summary stats:")
print(rfm[['recency', 'frequency', 'monetary']].describe().round(2))


# ============================================================
# STEP 5 — SCORE R, F, M ON 1 TO 4 SCALE
# Lower recency = higher R score (more recent = better)
# Higher frequency = higher F score
# Higher monetary = higher M score
# ============================================================

# Recency: reversed (lower days = better = score 4)
rfm['R'] = pd.qcut(rfm['recency'],  q=4, labels=[4, 3, 2, 1]).astype(int)

# Frequency and Monetary: higher = better = score 4
# rank(method='first') handles duplicate values cleanly
rfm['F'] = pd.qcut(rfm['frequency'].rank(method='first'), q=4, labels=[1, 2, 3, 4]).astype(int)
rfm['M'] = pd.qcut(rfm['monetary'].rank(method='first'),  q=4, labels=[1, 2, 3, 4]).astype(int)

rfm['RFM_Score'] = rfm['R'] + rfm['F'] + rfm['M']

print(f"\nRFM Score range : {rfm['RFM_Score'].min()} to {rfm['RFM_Score'].max()}")


# ============================================================
# STEP 6 — ASSIGN CUSTOMER SEGMENTS
# Based on combined RFM score (max = 12, min = 3)
# ============================================================

def assign_segment(score):
    if score >= 10:
        return 'Champion'
    elif score >= 8:
        return 'Loyal'
    elif score >= 6:
        return 'Potential Loyalist'
    elif score >= 4:
        return 'At Risk'
    else:
        return 'Dormant'

rfm['segment'] = rfm['RFM_Score'].apply(assign_segment)

print(f"\nSegment distribution:")
print(rfm['segment'].value_counts())


# ============================================================
# STEP 7 — ENRICH WITH CUSTOMER DEMOGRAPHICS
# Merge RFM scores with customer master data
# ============================================================

# Rename typo column in customers
customers = customers.rename(columns={'fisrt_name': 'first_name'})

rfm_enriched = rfm.merge(
    customers[[
        'customer_id', 'first_name', 'second_name',
        'gender', 'state', 'occupation',
        'customer_segment', 'annual_income'
    ]],
    on='customer_id',
    how='left'
)

# Round monetary for readability
rfm_enriched['monetary'] = rfm_enriched['monetary'].round(2)

print(f"\nEnriched RFM table shape : {rfm_enriched.shape}")
print(f"Columns : {list(rfm_enriched.columns)}")


# ============================================================
# STEP 8 — EXPORT FOR POWER BI
# ============================================================

output_cols = [
    'customer_id', 'first_name', 'second_name',
    'gender', 'state', 'occupation', 'customer_segment', 'annual_income',
    'recency', 'frequency', 'monetary',
    'R', 'F', 'M', 'RFM_Score', 'segment'
]

rfm_enriched[output_cols].to_csv('rfm_segments.csv', index=False)

print("\n✅ rfm_segments.csv exported successfully")
print(f"   Rows    : {rfm_enriched.shape[0]}")
print(f"   Columns : {len(output_cols)}")


# ============================================================
# STEP 9 — QUICK INSIGHTS SUMMARY
# Print before loading into Power BI
# ============================================================

print("\n" + "="*55)
print("QUICK INSIGHTS")
print("="*55)

total = rfm_enriched.shape[0]
for seg in ['Champion', 'Loyal', 'Potential Loyalist', 'At Risk', 'Dormant']:
    count = (rfm_enriched['segment'] == seg).sum()
    pct   = count / total * 100
    avg_m = rfm_enriched.loc[rfm_enriched['segment'] == seg, 'monetary'].mean()
    print(f"{seg:<22} : {count:>5} customers ({pct:4.1f}%) | Avg Spend: ₹{avg_m:>10,.2f}")

print(f"\nTop 5 customers by total spend:")
top5 = rfm_enriched.nlargest(5, 'monetary')[['customer_id','first_name','monetary','segment']]
print(top5.to_string(index=False))
