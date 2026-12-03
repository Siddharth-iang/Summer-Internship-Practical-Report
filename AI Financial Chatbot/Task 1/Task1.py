from IPython.display import display
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

# Automatically identify the folder containing Task1.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load CSV using its absolute path
csv_path = os.path.join(BASE_DIR, "Final_Report.csv")

data = pd.read_csv(csv_path)

print("Dataset loaded successfully!")
print("\nDataset Information:")
print(data.head(10))

print("\nDataset Shape:", data.shape)

print("\nMissing Values:")
print(data.isnull().sum())

# 4. Sort data chronologically
data = data.sort_values(
    by=["Company", "Year"]
).reset_index(drop=True)

# 5. Calculate year-by-year growth rates
financial_columns = {
    "Total Revenue": "Revenue Growth (%)",
    "Net Income": "Net Income Growth (%)",
    "Total Assets": "Assets Growth (%)",
    "Total Liabilities": "Liabilities Growth (%)",
    "Cash Flow from Operating Activities":
        "Cash Flow from Operations Growth (%)"
}

for column, growth_column in financial_columns.items():
    data[growth_column] = (
        data.groupby("Company")[column]
        .pct_change(fill_method=None) * 100
    )

# 6. Display calculated growth rates
print("\nFinancial Data with Growth Rates:")
display(data)

# 7. Calculate average growth rates
growth_columns = list(financial_columns.values())

summary = (
    data.groupby("Company")[growth_columns]
    .mean()
    .reset_index()
)

print("\nAverage Year-by-Year Growth Rates (%):")
display(summary)

# 8. Visualize revenue comparison
plt.figure(figsize=(10, 6))

sns.lineplot(
    data=data,
    x="Year",
    y="Total Revenue",
    hue="Company",
    marker="o"
)

plt.title("Total Revenue Comparison (2021-2023)")
plt.xlabel("Financial Year")
plt.ylabel("Total Revenue")
plt.xticks([2021, 2022, 2023])
plt.grid(True)
plt.tight_layout()
plt.show()

# 9. Visualize net income comparison
plt.figure(figsize=(10, 6))

sns.barplot(
    data=data,
    x="Year",
    y="Net Income",
    hue="Company"
)

plt.title("Net Income Comparison (2021-2023)")
plt.tight_layout()
plt.show()

# 10. Export processed dataset
data.to_csv("final_data_report.csv", index=False)

# 11. Export summary report
summary.to_csv("Summary_final_report.csv", index=False)

print("\nTask 1 completed successfully!")
print("Generated files:")
print("- final_data_report.csv")
print("- Summary_final_report.csv")

# python "NLP2SQL/AI Financial Chatbot/Task 1/Task1.py"