import pandas as pd
import mysql.connector

# 1. Connect
db = mysql.connector.connect(
    host="localhost", user="root", password="Anushka@4321", database="telecom_audit"
)

# 2. SQL Query to find "At-Risk" customers
query = """
SELECT customerID, MonthlyCharges, TotalCharges, tenure 
FROM churn_raw 
WHERE Churn = 'No' 
AND InternetService = 'Fiber optic' 
AND PaymentMethod = 'Electronic check' 
AND Contract = 'Month-to-month'
"""

at_risk_df = pd.read_sql(query, db)

# 3. Calculate the "At-Risk Revenue"
total_at_risk_revenue = at_risk_df['MonthlyCharges'].sum()

print(f"✅ Found {len(at_risk_df)} customers at high risk of churning.")
print(f"💰 Total Monthly Revenue at stake: ${total_at_risk_revenue:,.2f}")

# 4. Save this list for the Marketing Team
at_risk_df.to_csv('D:/Anushka/MNC Projects 2026/Telecom churn audit/Reports/high_risk_customers.csv', index=False)
print("📂 High-risk list saved to 'reports/high_risk_customers.csv'")

db.close()