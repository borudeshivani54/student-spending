import pandas as pd
import matplotlib.pyplot as plt

# Load and clean
df = pd.read_excel("student_spending_analysis.xlsx", sheet_name="Data")
df = df.drop_duplicates()
cats = ["Food", "Travel", "Phone", "Entertainment"]
df = df.dropna(subset=["Living", "Pocket Money"] + cats)

# Calculate
df["Total Spend"] = df[cats].sum(axis=1)
df["Savings"] = df["Pocket Money"] - df["Total Spend"]

# Results
avg = df[cats].mean().sort_values(ascending=False)
group = df.groupby("Living")[["Total Spend", "Savings"]].mean()
print(avg.round(0))
print(group.round(0))
print(f"{(df['Savings'] > 0).mean():.0%} of students save money")

# Charts
avg.plot(kind="bar", title="Average monthly spend (₹)")
plt.tight_layout()
plt.savefig("spend_by_category.png")
plt.show()

group.plot(kind="bar", title="Hostel vs home (₹)")
plt.tight_layout()
plt.savefig("hostel_vs_home.png")
plt.show()