import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# SQL Connection
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="12345678",          # Changed password
    database="nutrition_system"
)

# Load daily_summary
query = "SELECT * FROM daily_summary"
df = pd.read_sql(query, conn)

# Close the connection
conn.close()

# Print daily_summary
print("Sample of daily_summary:")
print(df.head())

# Health Risk Score
plt.figure(figsize=(10, 5))
plt.plot(df['meal_date'], df['health_risk_score'], marker='o')
plt.xticks(rotation=45)
plt.title("Daily Health Risk Score")
plt.xlabel("Date")
plt.ylabel("Health Risk Score")
plt.grid(True)
plt.tight_layout()

plt.savefig("health_nutrition_system")

# Show plot 
plt.show()


# Risk Classification
def classify(score):
    if score >= 80:
        return "Low Risk"
    elif score >= 60:
        return "Moderate Risk"
    else:
        return "High Risk"

df["risk_level"] = df["health_risk_score"].apply(classify)

# Print classification
print("\nHealth Risk Classification:")
print(df[['meal_date', 'health_risk_score', 'risk_level']].head(10))

# Optional, save CSV
# df.to_csv("health_risk_with_classification.csv", index=False)
