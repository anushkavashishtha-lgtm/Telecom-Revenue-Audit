# 📉 Telecom Revenue Leakage Audit (Python & SQL)

### 💰 Business Impact: Identified $139,130.85 in Monthly Revenue Leakage
This project performs a deep-dive financial audit of a Telecom company to identify why high-value customers are churning and provides a data-driven recovery strategy.

---

## 📂 Project Structure
- **/scripts**: Python scripts for MySQL connection and Data Analysis.
- **/reports**: Visualizations and the "High-Risk" customer list.
- **/data**: Source dataset (Telco Churn).

### 🛠️ Script Descriptions
- **System_Check.py**: Initial environment setup and database connection verification.
- **Day2_Audit.py**: SQL-to-Python pipeline to identify the $139k monthly revenue leak.
- **Day3_Investigation.py**: Deep-dive analysis into Fiber Optic churn and visualization of payment friction.
- **Day4_RecoveryList.py**: Final extraction script generating the targeted high-risk customer list for marketing.

## 🔍 Key Findings
1. **The Fiber Optic Mystery:** Fiber Optic users contribute the most to revenue loss.
2. **The Payment Friction:** Customers using **Electronic Checks** churn at a significantly higher rate than those on Auto-pay.
3. **The Onboarding Gap:** Most churn occurs within the first 6 months of tenure.

## 🚀 Recommendation
Implemented an automated "At-Risk" identification script that generates a CSV of customers for the marketing team. Suggested a **$5 Auto-pay incentive** which yields a **10x ROI** compared to the cost of churn.