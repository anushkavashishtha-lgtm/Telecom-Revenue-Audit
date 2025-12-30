import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# 1. SETUP THE CONNECTION
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Anushka@4321",  # <--- STOP! CHANGE THIS TO YOUR REAL PASSWORD
        database="telecom_audit"
    )

    # 2. LOAD DATA
    query = "SELECT * FROM churn_raw"
    df = pd.read_sql(query, db)
    print(f"✅ Successfully loaded {len(df)} rows from the database.")

    # 3. CLEAN DATA (Changing Text to Numbers)
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df['MonthlyCharges'] = pd.to_numeric(df['MonthlyCharges'], errors='coerce')

    # 4. CALCULATE AUDIT FINDING
    # Filter for customers who churned (Churn = 'Yes')
    churned_customers = df[df['Churn'] == 'Yes']
    total_revenue_lost = churned_customers['MonthlyCharges'].sum()

    print("-" * 40)
    print(f"💰 AUDIT RESULT: Total Monthly Revenue Loss is ${total_revenue_lost:,.2f}")
    print("-" * 40)

    service_loss = churned_customers.groupby('InternetService')['MonthlyCharges'].sum()
    service_loss.plot(kind='bar', color=['skyblue', 'salmon', 'lightgreen'])
    plt.title('Monthly Revenue Loss by Internet Service')
    plt.ylabel('Loss in Dollars ($)')
    plt.xlabel('Service Type')
    plt.savefig('churn_revenue_loss.png')
    print("✅ Chart saved as 'churn_revenue_loss.png'!")
    plt.show()
    db.close()

except Exception as e:
    print(f"❌ Error: {e}")