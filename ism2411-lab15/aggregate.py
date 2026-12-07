

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("data/clean_sales.csv")
print(df.columns)

# --- EXERCISE 1: ---
# Business question: Which region brings in the most revenue?

region_rev = df.groupby("region")["revenue"].sum().reset_index()
region_rev = region_rev.sort_values("revenue", ascending=False)
print(region_rev)

# --- EXERCISE 5: Seaborn version of the Q1 chart ---
sns.barplot(data=region_rev, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()

# Finding: South drove $610,186 in revenue, the most of any region and about 29% above the regional average of $474,613.
# Seaborn difference: it takes the DataFrame and column names directly,
# so it needs less code than matplotlib's separate x and y lists.

# --- EXERCISE 2: ---
# Business question: Which months bring in the most revenue, and when is the business busiest?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum()
print(monthly)

plt.plot(monthly.index, monthly.values, marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()

peak = monthly.idxmax()
pct_above = (monthly.max() / monthly.mean() - 1) * 100
print(peak, pct_above)

# Finding: December was the peak month at $200,429.03, about 25.9% above the monthly average.

# --- EXERCISE 3: ---
# Business question: What does a typical order look like, and are a few big orders skewing the average?

plt.hist(df["revenue"], bins=20, color="steelblue", edgecolor="white")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()

print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())

# Finding: The distribution is right-skewed (mean $412.76 vs. median $145.00),
# so the median is the better measure of a typical order because a few very large orders inflate the mean.

# --- EXERCISE 4: ---
# Business question: Which product category brings in the most revenue?
# Chart type: bar chart, because I'm comparing totals across a handful of categories.

category_rev = df.groupby("product_category")["revenue"].sum().sort_values(ascending=False)
print(category_rev)

category_rev.plot(kind="bar", color="steelblue")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()

# Finding: Electronics had the most revenue at $627,982.77, about 32.4% of the total.

# --- EXERCISE 6: ---
# Business question: Which region has the most orders, and which has the highest average order value?

region_summary = df.groupby("region")["revenue"].agg(total_revenue="sum", order_count="count")
region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print(region_summary)

# Answer: South has the most orders (1,465), and North has the highest average order value ($459.07).

"""
SELF-ASSESSMENT
1. Someone seeing my four charts for 10 seconds could state each key finding,
because every chart has a clear title and labeled axes. The Q3 histogram is the weakest,
since the skew is only obvious if you read the finding.

2. Findings as numbers with context:
   - Q1: South drove $610,186 in revenue, the most of any region and about 29% above the regional average of $474,613.
   - Q2: December drove $200,429 in revenue, about 25.9% above the monthly average.
   - Q3: The mean order was $412.76 vs. a median of $145.00, so the mean is about 185% above the median.

3. Something that felt difficult during this lab was knowing where each piece of code goes in the script
and how to read the output to write the findings.
"""