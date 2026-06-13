# Retention Strategy & Budget Prioritization

**Project:** D2C Customer Churn Intelligence & Retention Strategy  
**Date:** June 13, 2026  
**Snapshot Date:** 2025-09-30  

---

## 1. Segment-Specific Retention Recommendations
Based on the RFM segmentation combined with support tickets, returns, and web logs, we have defined tailored retention recommendations for each segment:

### 🏆 Champions
* **Profile:** Highest transaction frequency (~6.3 orders), highest gross spend (~4,892 INR), very low purchase recency (~16 days), and a low churn rate of **6.8%**.
* **Objective:** Maintain brand advocacy and prevent margin dilution.
* **Retention Actions:**
  * **VIP Loyalty Appreciation:** Offer early access to new product launches and exclusive VIP perks.
  * **Surprise & Delight:** Ship complimentary samples matching their preferred category (e.g., Skin Care) without requiring any purchase.
  * **Do NOT Discount:** Avoid generic coupon codes, as these customers buy at full price.

### 💙 Loyal Customers
* **Profile:** Active buying behavior (~33 days recency), solid purchase value (~2,865 INR), and moderate ticket volumes. Churn rate is **21.0%**.
* **Objective:** Keep engaged and cross-sell to maximize lifetime value.
* **Retention Actions:**
  * **Category Cross-Selling:** Recommend categories they have not purchased yet based on their preferred category.
  * **Loyalty Tier Upgrades:** Invite them to join the next loyalty tier (e.g. upgrade from Silver to Gold) with a small point multiplier incentive.

### ⚠️ At-Risk Customers
* **Profile:** High historical spend (~2,864 INR), but showing severe inactivity (~86 days recency) or unresolved complaints with negative sentiments. Churn rate is **51.7%**.
* **Objective:** Immediate rescue and customer service remediation.
* **Retention Actions:**
  * **Support Escalation & Concierge outreach:** Manually review their support history, waive any shipping or return fees, and have senior agents reach out to resolve outstanding disputes.
  * **Win-back Incentives:** Offer a high-value, personalized incentive (e.g. 25% off their favorite product) along with a feedback survey.

### 🏷️ Discount-Sensitive Customers
* **Profile:** Moderate recency (~24 days), low order value (~720 INR), high average discount rate (~32.2%), and a churn rate of **25.5%**.
* **Objective:** Push average order value (AOV) and protect profit margins.
* **Retention Actions:**
  * **Bundled Threshold Offers:** Run offers such as "Buy 2, Get 1 Free" or "Save 30% when spending 1,500 INR or more" to force higher order values.
  * **Flash Sales:** Direct them to limited-time clearing sales of overstock inventory.

### 💤 Dormant Customers
* **Profile:** Long-term purchase inactivity (~216 days recency), web inactivity (>30 days), but historically valuable (~2,143 INR). High churn rate of **90.3%**.
* **Objective:** Cost-effective reactivation.
* **Retention Actions:**
  * **Automated Email Re-engagement:** Run low-cost, automated email drips ("We miss you") featuring a high incentive.
  * **Limit Outbound Spend:** Do not allocate manual support resources or expensive direct mailers to this segment.

### 🆕 New Customers
* **Profile:** Recent signups (~18 days recency), single purchase (~967 INR), low support contact, and a churn rate of **23.1%**.
* **Objective:** Drive the second purchase to cement habituation.
* **Retention Actions:**
  * **Nurture Drips:** Send onboarding guides on product usage (e.g., skin routine steps).
  * **Second Purchase Discount:** Offer a "15% off your next purchase" code valid for 30 days.

---

## 2. Budget Prioritization Plan
We assume a limited retention campaign budget of **100,000 INR** for the quarter. 

### Budget Allocation and Priority

| Segment | Churn Risk | Priority | Budget Share | Estimated Cost per Cust | Target Audience Size | Core Strategic Goal |
|---|---|---|---|---|---|---|
| **At-Risk Customers** | High (51.7%) | **1 (Highest)** | 45% (45,000 INR) | 150 INR | 300 selected | Resolve customer support issues and provide high-value win-back offers. |
| **Loyal Customers** | Moderate (21.0%) | **2** | 20% (20,000 INR) | 50 INR | 400 | Cross-sell and offer loyalty tier upgrades to prevent them from becoming at-risk. |
| **New Customers** | Moderate (23.1%) | **3** | 10% (10,000 INR) | 100 INR | 100 | Onboarding campaigns to secure the critical second purchase. |
| **Champions** | Very Low (6.8%) | **4** | 10% (10,000 INR) | 100 INR | 100 | VIP loyalty perks and surprise sample gifts (non-discounted). |
| **Discount-Sensitive** | Moderate (25.5%) | **5** | 10% (10,000 INR) | 30 INR | 330 | Low-cost automated email offers with volume thresholds. |
| **Dormant & Occasional**| Very High (>75%) | **6** | 5% (5,000 INR) | 5 INR | 1,000 | Purely automated re-engagement emails. Zero high-cost direct sales. |

### Rationale for Prioritizing At-Risk Customers First
The **At-Risk** segment represents the **highest return on investment (ROI)** for the brand because:
1. **High Historical Value:** They have spent an average of ~2,864 INR, proving their high customer lifetime value (CLV) potential.
2. **Actionable Churn Drivers:** A significant portion of their churn risk is driven by friction (complaints, returns), which the support team can directly address.
3. **Rescue Window:** Unlike Dormant customers (who have already disengaged with 90% churn rate), At-Risk customers are in a transition phase. A timely resolution and win-back incentive can turn them back into active buyers.
