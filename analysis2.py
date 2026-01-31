import pandas as pd
import numpy as np

# 1. Read Excel file
df = pd.read_excel("Customer_Expenses_Analysis - Copy.xlsx")

# 2. Basic check
print(df.head())
print(df.columns)
print(df.info())

# 3. Missing values check
print("\nMissing values:\n", df.isnull().sum())

# 4. Ensure numeric columns
df['Spending_Amount'] = pd.to_numeric(df['Spending_Amount'], errors='coerce')
df['Monthly_Income'] = pd.to_numeric(df['Monthly_Income'], errors='coerce')

# 5. Drop rows where Spending_Amount is missing
df = df.dropna(subset=['Spending_Amount'])

# 6. KPI calculations
total_spend = df['Spending_Amount'].sum()
avg_spend = df['Spending_Amount'].mean()
max_spend = df['Spending_Amount'].max()

print("\nKPI:")
print("Total Spending:", total_spend)
print("Average Spending:", avg_spend)
print("Max Spending:", max_spend)

# 7. Category-wise spending
category_spend = df.groupby('Category')['Spending_Amount'].sum()
print("\nCategory-wise spending:\n", category_spend)

# Top Category
top_category = category_spend.idxmax()
top_category_amount = category_spend.max()

print("Top Category:", top_category)
print("Top Category Spending:", top_category_amount)

# 8. Payment method distribution
payment_dist = df['Payment_Method'].value_counts()
print("\nPayment Method Distribution:\n", payment_dist)

# 9. Location (City) wise spending
city_spend = df.groupby('City')['Spending_Amount'].sum()
print("\nCity-wise spending:\n", city_spend)

# 10. Export cleaned data for Power BI (Excel or CSV)
df.to_excel("Clean_Customer_Spending_Data.xlsx", index=False)
# or
df.to_csv("Clean_Customer_Spending_Data.csv", index=False)

print("\n✅ Clean file exported successfully")
