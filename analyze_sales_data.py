# ------------------------------------------------------------
# Analyzing Data with Pandas and Visualizing Results with Matplotlib
# Author: Eric Mwangi (Tayric)
# ------------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------------------------------
# Task 1: Load and Explore the Dataset
# ------------------------------------------------------------

try:
    # Load dataset (you can replace with your own CSV file)
    df = pd.read_csv("sales.csv")
    print(" Dataset loaded successfully!\n")

except FileNotFoundError:
    print(" Error: sales.csv not found. Please check the file path.")
    exit()

# Display the first few rows
print(" First 5 rows of the dataset:")
print(df.head(), "\n")

# Check data info and missing values
print(" Dataset Info:")
print(df.info(), "\n")

print("🔹 Missing Values:")
print(df.isnull().sum(), "\n")

# Clean missing data (if any)
df = df.dropna()   # You can also use df.fillna() to fill missing values

# ------------------------------------------------------------
# Task 2: Basic Data Analysis
# ------------------------------------------------------------

print(" Statistical Summary:")
print(df.describe(), "\n")

# Group by Product and get mean Revenue
grouped = df.groupby('Product')['Revenue (Ksh)'].mean()
print(" Average Revenue by Product:")
print(grouped, "\n")

# Identify total revenue, best product, and best day
total_revenue = df['Revenue (Ksh)'].sum()
best_product = df.loc[df['Quantity sold'].idxmax(), 'Product']
best_day = df.loc[df['Revenue (Ksh)'].idxmax(), 'Date']

print(f"Total Revenue: {total_revenue}")
print(f"Best-Selling Product: {best_product}")
print(f"Highest Sales Day: {best_day}\n")

# ------------------------------------------------------------
# Task 3: Data Visualization
# ------------------------------------------------------------

# 1. Line Chart — Revenue Over Time
plt.figure(figsize=(8,4))
plt.plot(df['Date'], df['Revenue (Ksh)'], marker='o')
plt.title("Revenue Over Time")
plt.xlabel("Date")
plt.ylabel("Revenue (Ksh)")
plt.grid(True)
plt.show()

# 2. Bar Chart — Average Revenue by Product
plt.figure(figsize=(6,4))
grouped.plot(kind='bar', color='skyblue')
plt.title("Average Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Average Revenue (Ksh)")
plt.grid(True)
plt.show()

# 3. Histogram — Distribution of Revenue
plt.figure(figsize=(6,4))
plt.hist(df['Revenue (Ksh)'], bins=5, color='orange', edgecolor='black')
plt.title("Revenue Distribution")
plt.xlabel("Revenue (Ksh)")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# 4.Scatter Plot — Quantity vs Revenue
plt.figure(figsize=(6,4))
sns.scatterplot(data=df, x='Quantity sold', y='Revenue (Ksh)', hue='Product', s=100)
plt.title("Relationship Between Quantity Sold and Revenue")
plt.xlabel("Quantity Sold")
plt.ylabel("Revenue (Ksh)")
plt.grid(True)
plt.show()

# ------------------------------------------------------------
# Findings
# ------------------------------------------------------------
print(" Findings / Observations:")
print("- Revenue increases with higher quantity sold.")
print("- Some products contribute more consistently to revenue.")
print("- The best-selling product generates the highest revenue on", best_day)
print("- Revenue distribution shows moderate variation across sales.\n")
