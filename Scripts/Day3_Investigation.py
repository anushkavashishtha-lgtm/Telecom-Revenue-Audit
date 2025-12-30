import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

try:
    # 1. CONNECT
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Anushka@4321",  # <-- Check this carefully!
        database="telecom_audit"
    )
    
    # 2. LOAD
    df = pd.read_sql("SELECT * FROM churn_raw", db)
    print("✅ Connection Successful! Data loaded.")

    # 3. FILTER & PLOT
    # We only want to look at customers who left
    churn_df = df[df['Churn'] == 'Yes']

    # Create the chart
    plt.figure(figsize=(10, 6))
    sns.countplot(data=churn_df, x='InternetService', hue='PaymentMethod')
    
    plt.title('Churn Audit: Service vs Payment Method')
    
    # 4. SAVE
    # This saves it into your 'reports' folder
    plt.savefig('D:/Anushka/MNC Projects 2026/Telecom churn audit/Reports/payment_audit_fix.png')
    print("✅ Chart saved to /reports folder.")
    
    plt.show()

    db.close()

except mysql.connector.Error as err:
    print(f"❌ MySQL Error: {err}")
except Exception as e:
    print(f"❌ Other Error: {e}")