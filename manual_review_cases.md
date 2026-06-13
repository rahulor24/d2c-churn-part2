# Customer Manual Review Cases

This document details the manual audit of **10 specific customer profiles** exhibiting ambiguous or contradictory behavior as of the snapshot date (`2025-09-30`). For each customer, we analyze their RFM metrics, support logs, return rates, and web activity, and define a custom retention strategy.

---

### Case 1: `CUST00006` (High Spender with Negative Support Tickets)
* **Profile:** Recency: 51 days | Frequency: 4 | Monetary: 2,989.58 INR | Return Rate: 25.0% | Support Tickets: 2 (100% negative sentiment) | Last Visit: 1 day ago.
* **Why it is ambiguous:** High frequency and spend indicate loyalty, but they have experienced issues with 25% of their orders and have raised 2 negative support tickets. Their last visit was yesterday, meaning they are still actively visiting.
* **Action:** Proactive Support outreach. Do not offer discounts. Have a customer relationship manager reach out to apologize for the support friction, resolve any pending issues, and offer a complimentary loyalty gift.

### Case 2: `CUST00026` (High Value, Inactive with Support Frictions)
* **Profile:** Recency: 72 days | Frequency: 3 | Monetary: 3,561.39 INR | Return Rate: 33.3% | Support Tickets: 1 (100% negative sentiment) | Last Visit: 26 days ago.
* **Why it is ambiguous:** Very high average order value, but they have been inactive for over 2 months. They experienced a return and raised a negative ticket, after which they stopped visiting.
* **Action:** High Churn Risk. Send a "We want to make things right" email with a 500 INR credit (valid for 14 days) and direct phone line to support to settle the previous dispute.

### Case 3: `CUST00027` (High Spend, Single Purchase, 100% Return Rate)
* **Profile:** Recency: 70 days | Frequency: 1 | Monetary: 2,128.34 INR | Return Rate: 100% | Support Tickets: 1 (0% negative sentiment) | Last Visit: 18 days ago.
* **Why it is ambiguous:** This customer made a single large order of 2,128 INR, but returned the entire purchase. They technically have zero net spend, but are still visiting the website.
* **Action:** Fit/Quality Issue. They want to buy, but had a bad product experience. Send a personalized questionnaire about their skin/hair type and offer a free sample box with zero shipping fees.

### Case 4: `CUST00030` (Active Spender with Multiple Negative Tickets)
* **Profile:** Recency: 5 days | Frequency: 5 | Monetary: 2,819.98 INR | Return Rate: 0% | Support Tickets: 2 (100% negative sentiment) | Last Visit: 3 days ago.
* **Why it is ambiguous:** Highly active buyer who has ordered 5 times. However, they have raised 2 negative tickets recently, indicating they are very frustrated but still purchasing.
* **Action:** Risk Mitigation. Call them directly to resolve the ticket issues. Offer them a free upgrade to Gold/Platinum loyalty tier as an apology for the service issues.

### Case 5: `CUST00042` (High Spender, Inactive with Complaints)
* **Profile:** Recency: 87 days | Frequency: 5 | Monetary: 4,306.00 INR | Return Rate: 0% | Support Tickets: 2 (50% negative sentiment) | Last Visit: 14 days ago.
* **Why it is ambiguous:** High-value champion customer in the past (5 orders, 4,306 INR spend), but has not ordered in nearly 3 months and has visited recently without ordering.
* **Action:** Win-back campaign. Offer a personalized "Re-engage" discount of 20% off their most purchased category (from orders history) to bring them back.

### Case 6: `CUST00048` (Inactive Spender with Returns but No Tickets)
* **Profile:** Recency: 61 days | Frequency: 4 | Monetary: 2,450.45 INR | Return Rate: 25.0% | Support Tickets: 0 | Last Visit: 12 days ago.
* **Why it is ambiguous:** They have ordered 4 times but returned one. They have not raised any support tickets, indicating they are a "silent churner" who returns items without complaining.
* **Action:** Direct feedback loop. Email a feedback request offering a 150 INR coupon in exchange for their opinion on their return experience.

### Case 7: `CUST00050` (Atypical Champion with Returns)
* **Profile:** Recency: 0 days | Frequency: 2 | Monetary: 2,026.54 INR | Return Rate: 50.0% | Support Tickets: 0 | Last Visit: 0 days ago.
* **Why it is ambiguous:** They ordered today, but they have returned 50% of their total orders. They are actively engaged, but their high return rate hurts profitability.
* **Action:** Optimize AOV. Provide size/shade charts or personalized recommendations to reduce returns, rather than coupon codes.

### Case 8: `CUST00110` (Active Spender who Churned despite High Engagement)
* **Profile:** Recency: 35 days | Frequency: 3 | Monetary: 2,424.80 INR | Return Rate: 0.0% | Support Tickets: 2 (50% negative sentiment) | Last Visit: 8 days ago | Churn Target: 1.
* **Why it is ambiguous:** They were highly active (recency 35 days) with good spend, but they ended up churning in the post-snapshot window. This highlights a critical model blindspot.
* **Action:** Post-Mortem. Their churn was likely triggered by the unresolved 50% negative ticket sentiment. In the future, any active spender with unresolved tickets must be flagged as "High Priority Churn Risk".

### Case 9: `CUST00129` (High Spend, Inactive but Active Web Visits)
* **Profile:** Recency: 83 days | Frequency: 3 | Monetary: 3,369.08 INR | Return Rate: 33.3% | Support Tickets: 1 (positive sentiment) | Last Visit: 2 days ago.
* **Why it is ambiguous:** They have not ordered in 83 days, but they visited the website 2 days ago. They are high spenders looking at products but not checking out.
* **Action:** Cart Abandonment Trigger. Target with automated web push notifications or personalized product recommendations based on their recent views.

### Case 10: `CUST00152` (Loyal Customer with Extreme Negative Tickets)
* **Profile:** Recency: 46 days | Frequency: 3 | Monetary: 2,730.26 INR | Return Rate: 0.0% | Support Tickets: 3 (100% negative sentiment) | Last Visit: 7 days ago.
* **Why it is ambiguous:** Solid loyalty history (3 orders, 2,730 INR spend), but they have raised 3 support tickets, all containing negative sentiment.
* **Action:** Urgent Call Outreach. Their account is on the verge of churn due to repeated customer service failures. Support team should call them directly to resolve the issue.
