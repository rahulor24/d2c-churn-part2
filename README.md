# Part 2: RFM Segmentation & Retention Strategy

This folder contains the deliverables for Part 2 of the Capstone Project: **D2C Customer Churn Intelligence & Retention API**.

## Overview
The goal of this part is to create customer segments using Recency, Frequency, and Monetary (RFM) values from order transaction history, combined with additional behavioral signals (support tickets, returns, web events) to recommend targeted retention actions under a limited campaign budget.

---

## Directory Structure
* `rfm_segmentation.py`: Python script performing order cleaning, RFM calculation, merging behavioral signals, segmenting customers, and exporting `segments.csv`.
* `rfm_segmentation.ipynb`: Jupyter notebook containing the interactive analysis, outputs, and segment profiling charts.
* `segments.csv`: Exported CSV containing customer segments and features.
* `retention_strategy.md`: Strategy memo detailing segment recommendations, prioritization logic, and quarterly budget allocation.
* `manual_review_cases.md`: Deep-dive audit of **10 specific customer IDs** exhibiting ambiguous behavior with tailored rescue plans.
* `requirements.txt`: Python package dependencies for running this part.

---

## Segmentation Rules
* **Champions:** Recency $\le 35$ days, Frequency $\ge 4$, Monetary $\ge 2500$ INR.
* **Loyal Customers:** Recency $\le 60$ days, Frequency $\ge 2$, Monetary $\ge 1000$ INR.
* **At-Risk Customers:** Purchased between 60 to 120 days ago with spend $\ge 500$ INR, OR active customer with $\ge 2$ support tickets and negative sentiment score.
* **Discount-Sensitive Customers:** Active purchase history with average discount percentage $\ge 15\%$.
* **Dormant Customers:** Purchase inactivity $> 120$ days and last web/app visit $> 30$ days.
* **New Customers:** Signed up within 60 days with exactly 1 purchase.
* **Occasional Customers:** All other customers who purchase occasionally but do not fit the above categories.

---

## Running Instructions

### 1. Prerequisites
Ensure Python (3.9+) is installed. Install the dependencies by running:
```bash
pip install -r requirements.txt
```

### 2. Run Segmentation
To run the automated customer segmentation:
```bash
python rfm_segmentation.py
```

### 3. Interactive Analysis
Open the Jupyter notebook `rfm_segmentation.ipynb` to view the profiling analysis:
```bash
jupyter notebook rfm_segmentation.ipynb
```
