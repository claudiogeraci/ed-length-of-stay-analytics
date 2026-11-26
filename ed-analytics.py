#!/usr/bin/env python
# coding: utf-8

# In[26]:


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Set plotting style
sns.set_theme(style="whitegrid")

# DATA LOADING & CLEANING PIPELINE


# Define file path
raw_data_path = r"C:\Users\claud\Dataset\ED_Sample_Analysis.csv"

# Load the raw dataset
print("--- Loading Raw Data ---")
df = pd.read_csv(raw_data_path)

# 1.1 Clean Column Names: Remove any accidental leading/trailing whitespace
df.columns = df.columns.str.strip()
print(f"Initial row count: {len(df):,}")

# 1.2 Remove Padding Rows: Drop rows where 'AttendanceID' is missing (empty trailing rows)
df = df.dropna(subset=["AttendanceID"])
print(f"Row count after dropping empty padding rows: {len(df):,}")

# 1.3 Handle Missing Values in Categorical Fields: Fill minor blanks in DepartureMode
df["DepartureMode"] = df["DepartureMode"].fillna("Unknown")

# 1.4 Standardize Data Types & Formats
# Convert 4HourBreach ('Y' / 'N') to a binary integer flag (1 for breach, 0 for within target)
df["Breach_Flag"] = np.where(df["4HourBreach"] == "Y", 1, 0)

# Extract Year from YearMonth or DepartureDate for yearly comparisons
df["Year"] = df["YearMonth"].astype(str).str[:4]

# Ensure DepartureDate is properly parsed as datetime using explicit DD/MM/YYYY format
df["DepartureDate"] = pd.to_datetime(
    df["DepartureDate"], format="%d/%m/%Y", errors="coerce"
)

print("   Data Cleaning Complete  \n")


# In[27]:


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Set plotting style
sns.set_theme(style="whitegrid")

# df active cleaned dataframe from the previous step
# (df = df.dropna(subset=['AttendanceID']))



#  AGGREGATIONS

# 1.1 Yearly Trend Analysis (Attendances & 4-Hour Performance Over Time)
yearly_trend = (
    df.groupby("Year")
    .agg(
        Total_Attendances=("AttendanceID", "count"),
        Breach_Count=("Breach_Flag", "sum"),
        Breach_Rate=("Breach_Flag", "mean"),
        Median_LOS=("LOS_Minutes", "median"),
        Mean_LOS=("LOS_Minutes", "mean"),
    )
    .reset_index()
)
yearly_trend["Breach_Rate_Pct"] = yearly_trend["Breach_Rate"] * 100

print("=== 1. YEARLY TRENDS (Attendances & Performance) ===")
print(
    yearly_trend[
        [
            "Year",
            "Total_Attendances",
            "Breach_Rate_Pct",
            "Median_LOS",
            "Mean_LOS",
        ]
    ]
)
print("-" * 70)


# 1.2 Arrival Mode Breakdown (Volume, Breach Rate, LOS)
arrival_breakdown = (
    df.groupby("ArrivalMode")
    .agg(
        Volume=("AttendanceID", "count"),
        Share_Pct=("AttendanceID", lambda x: (len(x) / len(df)) * 100),
        Breach_Rate_Pct=("Breach_Flag", lambda x: x.mean() * 100),
        Median_LOS=("LOS_Minutes", "median"),
    )
    .sort_values(by="Volume", ascending=False)
)

print("\n=== 2. BREAKDOWN BY ARRIVAL MODE ===")
print(arrival_breakdown)
print("-" * 70)


# 1.3 Departure Mode Breakdown (Volume, Breach Rate, LOS)
departure_breakdown = (
    df.groupby("DepartureMode")
    .agg(
        Volume=("AttendanceID", "count"),
        Share_Pct=("AttendanceID", lambda x: (len(x) / len(df)) * 100),
        Breach_Rate_Pct=("Breach_Flag", lambda x: x.mean() * 100),
        Median_LOS=("LOS_Minutes", "median"),
    )
    .sort_values(by="Volume", ascending=False)
)

print("\n=== 3. BREAKDOWN BY DEPARTURE MODE ===")
print(departure_breakdown)
print("-" * 70)


# 1.4 Specialty Bottlenecks Breakdown
specialty_breakdown = (
    df.groupby("AssignedToSpecialty")
    .agg(
        Volume=("AttendanceID", "count"),
        Share_Pct=("AttendanceID", lambda x: (len(x) / len(df)) * 100),
        Breach_Rate_Pct=("Breach_Flag", lambda x: x.mean() * 100),
        Median_LOS=("LOS_Minutes", "median"),
    )
    .sort_values(by="Volume", ascending=False)
)

print("\n=== 4. BREAKDOWN BY SPECIALTY (Top 10) ===")
print(specialty_breakdown.head(10))
print("-" * 70)



# CHARTS & VISUALIZATIONS


# Chart 1: Dual-Axis Trend Chart (Attendances vs. 4-Hour Breach Rate Over Time)
fig, ax1 = plt.subplots(figsize=(12, 6))

color = "#1f77b4"
ax1.set_xlabel("Year", fontsize=12, fontweight="bold")
ax1.set_ylabel("Total Attendances", color=color, fontsize=12, fontweight="bold")
ax1.plot(
    yearly_trend["Year"],
    yearly_trend["Total_Attendances"],
    color=color,
    marker="o",
    linewidth=2.5,
    label="Attendances",
)
ax1.tick_params(axis="y", labelcolor=color)

ax2 = ax1.twinx()
color = "#d62728"
ax2.set_ylabel(
    "4-Hour Breach Rate (%)", color=color, fontsize=12, fontweight="bold"
)
ax2.plot(
    yearly_trend["Year"],
    yearly_trend["Breach_Rate_Pct"],
    color=color,
    linestyle="--",
    marker="x",
    linewidth=2.5,
    label="Breach Rate %",
)
ax2.tick_params(axis="y", labelcolor=color)

plt.title(
    "Emergency Department: Annual Attendances vs. 4-Hour Breach Rate Trend",
    fontsize=14,
    pad=15,
    fontweight="bold",
)
fig.tight_layout()
plt.savefig("annual_attendances_vs_breach_trend.png", dpi=300)
plt.show()


# Chart 2: Bar Chart of Breach Rates Across Departure Modes
plt.figure(figsize=(10, 5))
sns.barplot(
    x=departure_breakdown.index,
    y=departure_breakdown["Breach_Rate_Pct"],
    palette="Blues_r",
)
plt.title(
    "4-Hour Breach Rate (%) by Departure Mode",
    fontsize=14,
    pad=15,
    fontweight="bold",
)
plt.xlabel("Departure Mode", fontsize=12, fontweight="bold")
plt.ylabel("Breach Rate (%)", fontsize=12, fontweight="bold")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("breach_rate_by_departure_mode.png", dpi=300)
plt.show()


# In[ ]:





