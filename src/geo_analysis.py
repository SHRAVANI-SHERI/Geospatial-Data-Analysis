import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('../data/sales_data.csv')

print("Geospatial Sales Dataset")
print(df)

# -----------------------------
# High Demand Areas
# -----------------------------
high_demand = df[df['Demand'] == 'High']

print("\nHigh Demand Regions")
print(high_demand)

# -----------------------------
# Low Presence + High Demand
# -----------------------------
expansion = high_demand[high_demand['Stores'] <= 2]

print("\nRecommended Expansion Areas")
print(expansion)

# -----------------------------
# Visualization
# -----------------------------
plt.bar(df['Region'], df['Sales'])

plt.title("Regional Sales Analysis")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.show()

# -----------------------------
# Insights
# -----------------------------
print("\nInsights:")
print("Warangal and Karimnagar show high demand with fewer stores.")

# -----------------------------
# Suggestions
# -----------------------------
print("\nSuggestions:")
print("Expand business presence in high-demand low-store regions.")