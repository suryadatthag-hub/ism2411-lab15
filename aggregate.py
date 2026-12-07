import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

# The data has 108 missing regions and 65 missing dates.
# Those rows are excluded only from their related groupby calculation.

# Q1: Which region drives the most revenue?
by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
plt.close()

# South generated the most revenue at $605,454.95.
print("Top region:", by_region.iloc[0]["region"],
      f"${by_region.iloc[0]['revenue']:,.2f}")

# Q2: How does revenue trend by month?
monthly = df.groupby("month")["revenue"].sum().reset_index()
average_month = monthly["revenue"].mean()
peak = monthly.loc[monthly["revenue"].idxmax()]
above_average = (peak["revenue"] / average_month - 1) * 100

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o",
         linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()
plt.close()

# December revenue was $199,684.11, which was 26.48% above the monthly average.
print(f"December revenue was ${peak['revenue']:,.2f}, "
      f"which was {above_average:.2f}% above the monthly average.")

# Q3: What does the order size distribution look like?
# Seaborn replaces the Matplotlib histogram.
# kde=True adds a smooth curve that the original histogram did not have.
sns.set_theme(style="darkgrid")
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, kde=True, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
plt.close()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order: ${df['revenue'].mean():,.2f}")
# The distribution is right-skewed, so the median describes a typical
# order better because a few large orders pull the mean upward.

# Q4: Which product categories generate the most revenue?
# A horizontal bar chart compares category totals and makes long names readable.
by_category = df.groupby("product_category")["revenue"].sum().reset_index()
by_category = by_category.sort_values("revenue")

plt.figure(figsize=(10, 5))
plt.barh(by_category["product_category"], by_category["revenue"], color="#fbbf24")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
plt.close()

# Electronics generated $622,376.87, or 32.39% of total revenue.

# Multiple aggregations
region_summary = df.groupby("region").agg(
    {"revenue": "sum", "order_id": "count"}
).reset_index()
region_summary = region_summary.rename(
    columns={"revenue": "total_revenue", "order_id": "order_count"}
)
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print(region_summary.round(2))
# South has the most orders with 1,465.
# North has the highest average order value at $454.00.

# Self Assessment
# 1. The bar charts make it easy to compare regions and product categories.
#    The line chart shows the monthly changes, and the histogram shows that
#    most orders are small. More specific titles and dollar labels on the
#    bars would make the main findings easier to see in 10 seconds.
#
# 2. South generated $605,454.95, which was 28.61% above the average
#    of $470,758.98 across the four known regions.
#    December generated $199,684.11, which was 26.48% above the
#    monthly average of $157,883.43 for orders with valid dates.
#    Across all 4,695 orders, the mean order revenue was $409.32 and the
#    median was $144.99. The mean was 182.31% higher than the median
#    because a few large orders raised the average.
#
# 3. Grouping the data felt the most difficult. I need more practice
#    choosing the column to group by and understanding the results.
#    For the capstone, I want to check the grouped totals before
#    making the charts and explaining the findings.
