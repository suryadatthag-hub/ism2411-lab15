from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

folder = Path(__file__).resolve().parent
charts = folder / "charts"
charts.mkdir(exist_ok=True)
df = pd.read_csv(folder / "data/clean_sales.csv", parse_dates=["order_date"])

# The Lab 14 data has 108 missing regions and 65 missing dates.
# groupby leaves out rows missing the field used for that grouping.
# All rows remain available for the order distribution and category chart.

# --------------------------------------------------
# Revenue by region
# Which region generated the most revenue in 2025?
# --------------------------------------------------
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)
plt.figure(figsize=(9, 6))
bars = plt.bar(region_revenue["region"], region_revenue["revenue"],
               color=["#16847e", "#8eb5c9", "#8eb5c9", "#8eb5c9"])
plt.bar_label(bars, labels=[f"${value:,.2f}" for value in region_revenue["revenue"]],
              padding=5, fontsize=10)
plt.title("South leads regional revenue in 2025", fontsize=15, pad=15)
plt.xlabel("Region")
plt.ylabel("Total revenue ($)")
plt.gca().yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
plt.ylim(0, region_revenue["revenue"].max() * 1.18)
plt.figtext(0.5, 0.02, "Excludes 108 orders with no region ($38,736.25).", ha="center", fontsize=9)
plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig(charts / "q1_revenue_by_region.png", dpi=150)
plt.close()
# South had the highest revenue at $605,454.95.
print("South had the highest revenue at $605,454.95.")

# --------------------------------------------------
# Monthly revenue trend
# Which month had the highest revenue in 2025?
# --------------------------------------------------
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)
average_month = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
above_average = (peak_revenue / average_month - 1) * 100
plt.figure(figsize=(10, 6))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="#16847e", linewidth=2)
plt.axhline(average_month, color="#777777", linestyle="--", label=f"Monthly average: ${average_month:,.2f}")
plt.xticks(range(1, 13), ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
plt.title("December peaks at $199,684.11 in 2025", fontsize=15, pad=15)
plt.xlabel("Month")
plt.ylabel("Total revenue ($)")
plt.gca().yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
plt.ylim(0, peak_revenue * 1.2)
plt.legend(loc="lower right")
plt.grid(axis="y", alpha=0.25)
plt.figtext(0.5, 0.02, "Excludes 65 undated orders ($27,171.03).", ha="center", fontsize=9)
plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig(charts / "q2_monthly_trend.png", dpi=150)
plt.close()
# December revenue was $199,684.11, which was 26.48% above the 12-month average.
print(f"December revenue was ${peak_revenue:,.2f}, which was {above_average:.2f}% above the 12-month average.")

# --------------------------------------------------
# Order size distribution
# Are most orders close to the mean order revenue?
# --------------------------------------------------
median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")
plt.figure(figsize=(10, 6))
plt.hist(df["revenue"], bins=20, color="#8eb5c9", edgecolor="white")
plt.axvline(median_order, color="#136c66", linewidth=2,
            label=f"Median: ${median_order:,.2f}")
plt.axvline(mean_order, color="#ba582c", linestyle="--", linewidth=2,
            label=f"Mean: ${mean_order:,.2f}")
plt.title("A few large orders pull the mean above the median", fontsize=15, pad=15)
plt.xlabel("Order revenue ($)")
plt.ylabel("Number of orders")
plt.gca().xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
plt.legend()
plt.figtext(0.5, 0.02, "2025 | All 4,695 orders | 20 bins | Negative revenue represents returns.",
            ha="center", fontsize=9)
plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig(charts / "q3_order_distribution.png", dpi=150)
plt.close()
# The distribution is right-skewed, so the median better describes a typical
# order while the mean reflects the effect of a few very large orders.

# --------------------------------------------------
# Revenue by product category
# Which product categories drive the most revenue in 2025?
# --------------------------------------------------
# A horizontal bar chart makes category totals easy to compare and leaves
# enough space to read the longer category names.
category_revenue = df.groupby("product_category")["revenue"].sum().sort_values()
plt.figure(figsize=(10, 6))
bars = plt.barh(category_revenue.index, category_revenue.values,
                color=["#8eb5c9"] * (len(category_revenue) - 1) + ["#16847e"])
plt.bar_label(bars, labels=[f"${value:,.2f}" for value in category_revenue.values],
              padding=5, fontsize=9)
plt.title("Electronics leads product revenue at $622,376.87", fontsize=15, pad=15)
plt.xlabel("Total revenue ($)")
plt.ylabel("Product category")
plt.gca().xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
plt.xlim(0, category_revenue.max() * 1.28)
plt.figtext(0.5, 0.02, "2025 | Electronics accounts for 32.39% of total revenue.", ha="center", fontsize=9)
plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig(charts / "q4_custom.png", dpi=150)
plt.close()
