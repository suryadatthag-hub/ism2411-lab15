import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

# Exercise 1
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

print("Top region:", by_region.iloc[0]["region"],
      f"${by_region.iloc[0]['revenue']:,.2f}")

# Exercise 2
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

print(f"December revenue was ${peak['revenue']:,.2f}, "
      f"which was {above_average:.2f}% above the monthly average.")

# Exercise 3
sns.set_theme(style="darkgrid")
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#34d399", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
plt.close()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order: ${df['revenue'].mean():,.2f}")
print("The distribution is right-skewed, so the median describes a typical "
      "order better because a few large orders pull the mean upward.")

# Exercise 4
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

print("A horizontal bar chart compares category totals and makes long names readable.")
print("Electronics generated $622,376.87, or 32.39% of total revenue.")

# Exercise 5
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, kde=True, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
plt.close()

print("The Seaborn histogram adds a smooth curve that the Matplotlib histogram did not have.")

# Exercise 6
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
print("South has the most orders with 1,465.")
print("North has the highest average order value at $454.00.")

# Exercise 7

# Self Assessment
# 1. I believe that having more exact titles and dollar values on top of each
# bar on the graphs would allow one to more quickly determine the results.
#
# 2. South produced 28.61% higher than the mean for all four areas with
# $605,454.95. December produced 26.48% higher than the mean for all months
# with $199,684.11. There are also differences between the mean and median for
# the value of an order. The mean is $409.32 and the median is $144.99. This
# means that some large order values caused the mean to be higher than the
# median.
#
# 3. To me, grouping data has been the most challenging. I would like to gain
# experience on deciding what to group by and interpreting the group by. In my
# capstone I would like to look at the sums of grouped data before creating
# the graphs.
