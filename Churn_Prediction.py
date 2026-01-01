import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df=pd.read_csv("D:/Anushka/MNC Projects 2026/Telecom churn audit/Data/Telco-Customer-Churn.csv")

# 2. Quick Clean (Handling the 'TotalCharges' string issue)
df['TotalCharges']=pd.to_numeric(df['TotalCharges'], errors='coerce')
df.dropna(inplace=True)

# 3. Prepare Features (Removing IDs and Target)
x=df.drop(['customerID', 'Churn'], axis=1)
x=pd.get_dummies(x) # Convert text to numbers
y=df['Churn'].apply(lambda x: 1 if x=='Yes' else 0)

# 4. Train the AI
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
model=RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(x_train, y_train)

# 5. Output Results
print(f"Prediction Accuracy: {accuracy_score(y_test, model.predict(x_test))*100:.2f}%")


# 6. Calculate the 'Churn Probability' for every customer in the dataset
# [cite: 21] - This creates the data needed for proactive intervention
df['Churn_Probability'] = model.predict_proba(x)[:, 1]

# This is the "High-Risk" lead list mentioned in your projects
high_risk=df[(df['Churn']=='No') & (df['Churn_Probability']>0.7)]

# This provides the "Automated Solution" you listed on your resume
high_risk[['customerID', 'Churn_Probability', 'MonthlyCharges']].to_csv('D:/Anushka/MNC Projects 2026/Telecom churn audit/Reports/AI_Predicted_High_Risk.csv', index=False)

print(f"Success! Found {len(high_risk)} high-risk customers.")
print("The file 'AI_Predicted_High_Risk.csv' has been saved to your /reports folder.")

