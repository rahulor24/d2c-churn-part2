import os
import pandas as pd
import numpy as np

DATA_DIR = r"C:\Users\Lenovo\.gemini\antigravity\scratch\d2c_customer_churn\data"
OUTPUT_DIR = r"C:\Users\Lenovo\.gemini\antigravity\scratch\d2c_customer_churn\part2"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load raw datasets
customers_df = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
orders_df = pd.read_csv(os.path.join(DATA_DIR, "orders.csv"))
tickets_df = pd.read_csv(os.path.join(DATA_DIR, "support_tickets.csv"))
web_df = pd.read_csv(os.path.join(DATA_DIR, "web_events_snapshot.csv"))
labels_df = pd.read_csv(os.path.join(DATA_DIR, "churn_labels.csv"))
rfm_snapshot = pd.read_csv(os.path.join(DATA_DIR, "rfm_modeling_snapshot.csv"))

# Snapshot date
SNAPSHOT_DATE = pd.to_datetime("2025-09-30")

# 1. CLEAN ORDERS (Exclude duplicate-like records and post-snapshot records)
# Exclude orders with _DUP suffix
clean_orders = orders_df[~orders_df["order_id"].str.contains("_DUP", na=False)].copy()
# Convert order_date to datetime
clean_orders["order_date"] = pd.to_datetime(clean_orders["order_date"])
# Filter for orders on or before snapshot date (to prevent leakage)
pre_snapshot_orders = clean_orders[clean_orders["order_date"] <= SNAPSHOT_DATE].copy()

print(f"Total orders: {len(orders_df)}")
print(f"Clean orders pre-snapshot: {len(pre_snapshot_orders)}")

# 2. COMPUTE RFM METRICS FROM RAW DATA
# Group by customer_id to calculate Recency, Frequency, and Monetary
customer_orders = pre_snapshot_orders.groupby("customer_id")

# Recency: Days between SNAPSHOT_DATE and the most recent order_date
recency = customer_orders["order_date"].max().apply(lambda x: (SNAPSHOT_DATE - x).days)

# Frequency: Count of unique order_ids per customer
frequency = customer_orders["order_id"].nunique()

# Monetary: Sum of gross_amount per customer
monetary = customer_orders["gross_amount"].sum()

# Create RFM DataFrame
rfm_custom = pd.DataFrame({
    "recency_days": recency,
    "frequency": frequency,
    "monetary": monetary
}).reset_index()

# 3. MERGE WITH ADDITIONAL SIGNALS
# Signal A: Support Ticket metrics (sentiment, ticket count)
tickets_df["ticket_date"] = pd.to_datetime(tickets_df["ticket_date"])
pre_snapshot_tickets = tickets_df[tickets_df["ticket_date"] <= SNAPSHOT_DATE].copy()

ticket_stats = pre_snapshot_tickets.groupby("customer_id").agg(
    total_tickets=("ticket_id", "count"),
    avg_sentiment=("sentiment_score", "mean")
).reset_index()

# Signal B: Web/App Activity (sessions, abandoned carts, last visit days)
# Web activity snapshot is already as of 2025-09-30, so no date filter needed
web_stats = web_df[["customer_id", "sessions_30d", "abandoned_carts_30d", "last_visit_days_ago"]].copy()

# Signal C: Return Rate
return_stats = pre_snapshot_orders.groupby("customer_id").agg(
    return_rate=("returned", "mean"),
    avg_discount_pct=("discount_pct", "mean")
).reset_index()

# Merge all features
segmented_df = customers_df[["customer_id", "preferred_category", "loyalty_tier", "signup_date"]].copy()
segmented_df["signup_date"] = pd.to_datetime(segmented_df["signup_date"])
segmented_df["days_since_signup"] = segmented_df["signup_date"].apply(lambda x: (SNAPSHOT_DATE - x).days)

segmented_df = pd.merge(segmented_df, rfm_custom, on="customer_id", how="left")
segmented_df = pd.merge(segmented_df, ticket_stats, on="customer_id", how="left")
segmented_df = pd.merge(segmented_df, web_stats, on="customer_id", how="left")
segmented_df = pd.merge(segmented_df, return_stats, on="customer_id", how="left")

# Impute missing values for inactive users
segmented_df["recency_days"] = segmented_df["recency_days"].fillna(segmented_df["days_since_signup"]) # if no order, recency is days since signup
segmented_df["frequency"] = segmented_df["frequency"].fillna(0)
segmented_df["monetary"] = segmented_df["monetary"].fillna(0.0)
segmented_df["total_tickets"] = segmented_df["total_tickets"].fillna(0)
segmented_df["avg_sentiment"] = segmented_df["avg_sentiment"].fillna(0.0) # neutral
segmented_df["return_rate"] = segmented_df["return_rate"].fillna(0.0)
segmented_df["avg_discount_pct"] = segmented_df["avg_discount_pct"].fillna(0.0)

# Merge with churn label for validation
segmented_df = pd.merge(segmented_df, labels_df[["customer_id", "churn_next_60d"]], on="customer_id", how="left")

# 4. SEGMENTATION LOGIC
def assign_segment(row):
    r = row["recency_days"]
    f = row["frequency"]
    m = row["monetary"]
    tickets = row["total_tickets"]
    sentiment = row["avg_sentiment"]
    ret_rate = row["return_rate"]
    disc = row["avg_discount_pct"]
    last_visit = row["last_visit_days_ago"]
    abandoned = row["abandoned_carts_30d"]
    signup_days = row["days_since_signup"]
    
    # Segment 1: Champions (High spend, high frequency, recent purchase)
    if r <= 35 and f >= 4 and m >= 2500:
        return "Champions"
    
    # Segment 2: Loyal Customers (Moderate/high spend and frequency, active)
    if r <= 60 and f >= 2 and m >= 1000:
        return "Loyal Customers"
    
    # Segment 3: At-Risk Customers (Inactive purchase but historically valuable, or high tickets/complaints)
    if (60 < r <= 120 and m >= 500) or (r <= 60 and tickets >= 2 and sentiment < 0.0):
        return "At-Risk Customers"
    
    # Segment 4: Discount-Sensitive (High discount pct, active web engagement, lower margins)
    if r <= 60 and disc >= 0.15:
        return "Discount-Sensitive Customers"
    
    # Segment 5: Dormant Customers (Highly inactive purchase and web visits)
    if r > 120 and last_visit > 30:
        return "Dormant Customers"
    
    # Default Segment: General / Occasional Customers
    if signup_days <= 60 and f == 1:
        return "New Customers"
    
    return "Occasional Customers"

segmented_df["segment_name"] = segmented_df.apply(assign_segment, axis=1)

# Check segment counts and churn rates
print("\n=== SEGMENT STATISTICS ===")
summary = segmented_df.groupby("segment_name").agg(
    count=("customer_id", "count"),
    avg_recency=("recency_days", "mean"),
    avg_frequency=("frequency", "mean"),
    avg_monetary=("monetary", "mean"),
    avg_tickets=("total_tickets", "mean"),
    avg_return_rate=("return_rate", "mean"),
    avg_discount=("avg_discount_pct", "mean"),
    churn_rate=("churn_next_60d", "mean")
).reset_index()

print(summary.to_string(index=False))

# Save segments.csv
segments_out = segmented_df[["customer_id", "segment_name", "recency_days", "frequency", "monetary", "total_tickets", "return_rate"]]
segments_out.to_csv(os.path.join(OUTPUT_DIR, "segments.csv"), index=False)
print(f"\nSaved segments.csv to {OUTPUT_DIR}")

# Find some ambiguous customer IDs for the manual review cases (at least 10)
# Find customers with high spend but high return rates or high complaints
ambiguous = segmented_df[
    ((segmented_df["monetary"] >= 2000) & (segmented_df["return_rate"] >= 0.25)) |
    ((segmented_df["monetary"] >= 1500) & (segmented_df["total_tickets"] >= 3)) |
    ((segmented_df["frequency"] >= 3) & (segmented_df["recency_days"] > 90) & (segmented_df["last_visit_days_ago"] <= 5))
]
print(f"\nFound {len(ambiguous)} ambiguous cases for manual review:")
print(ambiguous[["customer_id", "segment_name", "recency_days", "frequency", "monetary", "total_tickets", "return_rate", "churn_next_60d"]].head(12))
