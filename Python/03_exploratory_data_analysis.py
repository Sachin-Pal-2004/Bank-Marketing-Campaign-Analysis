
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# 1. Define project paths
project_folder = Path(__file__).resolve().parent.parent

data_path = project_folder / "DataSets" / "bank_marketing_cleaned.csv"

screenshot_folder = project_folder / "Screenshots"
screenshot_folder.mkdir(exist_ok=True)

# 2. Load cleaned dataset
df = pd.read_csv(data_path)

print("========== EXPLORATORY DATA ANALYSIS ==========")

# 3. Analyse target variable
subscription_count = df["y"].value_counts()

print("\nSubscription Count:")
print(subscription_count)

# 4. Calculate percentages
subscription_percentage = df["y"].value_counts(normalize=True) * 100

print("\nSubscription Percentage:")
print(subscription_percentage.round(2))

# 5. Create subscription distribution chart
plt.figure(figsize=(8, 5))

ax = sns.countplot(
    data=df,
    x="y",
    hue="y",
    order=["no", "yes"],
    palette="Set2",
    legend=False
)

plt.title("Bank Marketing Subscription Distribution")
plt.xlabel("Term Deposit Subscription")
plt.ylabel("Number of Customers")

# Add count labels above bars
for container in ax.containers:
    ax.bar_label(container, fmt="%d", padding=3)

plt.tight_layout()

# 6. Save chart
chart_path = screenshot_folder / "01_subscription_distribution.png"

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

plt.show()

print("\nChart saved successfully:", chart_path)


# 7. Customer Age Analysis

print("\n========== CUSTOMER AGE ANALYSIS ==========")

# Average age by subscription
average_age = df.groupby("y")["age"].mean()

print("\nAverage Customer Age:")
print(average_age.round(2))

# Create age groups
age_bins = [0, 25, 35, 45, 55, 65, 100]

age_labels = [
    "Below 25",
    "25-34",
    "35-44",
    "45-54",
    "55-64",
    "65+"
]

df["age_group"] = pd.cut(
    df["age"],
    bins=age_bins,
    labels=age_labels,
    right=False
)

# Calculate subscription rate by age group
age_analysis = df.groupby(
    "age_group",
    observed=True
).agg(
    total_customers=("y", "count"),
    subscribed_customers=("y", lambda x: (x == "yes").sum())
)

age_analysis["subscription_rate"] = (
    age_analysis["subscribed_customers"]
    / age_analysis["total_customers"]
) * 100

print("\nAge Group Analysis:")
print(age_analysis.round(2))

# Visualise subscription rate
plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="age_group",
    y=df["y"].eq("yes").astype(int),
    hue="age_group",
    palette="viridis",
    legend=False
)

plt.title("Subscription Rate Across Customer Age Groups")
plt.xlabel("Customer Age Group")
plt.ylabel("Subscription Rate")

plt.tight_layout()

# Save chart
plt.savefig(
    screenshot_folder / "02_age_group_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# 8. Age group analysis table

age_analysis = df.groupby(
    "age_group",
    observed=True
).agg(
    total_customers=("y", "count"),
    subscribed_customers=("y", lambda x: (x == "yes").sum())
)

age_analysis["subscription_rate"] = (
    age_analysis["subscribed_customers"]
    / age_analysis["total_customers"]
) * 100

print("\nAge Group Analysis:")
print(age_analysis.round(2))


# CHART A: Total customers by age group

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=age_analysis.index.astype(str),
    y=age_analysis["total_customers"],
    color="steelblue"
)

plt.title("Total Customers by Age Group")
plt.xlabel("Customer Age Group")
plt.ylabel("Total Customers")

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "02_total_customers_by_age.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# CHART B: Subscription rate by age group

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=age_analysis.index.astype(str),
    y=age_analysis["subscription_rate"],
    color="seagreen"
)

plt.title("Subscription Rate Across Customer Age Groups")
plt.xlabel("Customer Age Group")
plt.ylabel("Subscription Rate")

from matplotlib.ticker import PercentFormatter

plt.gca().yaxis.set_major_formatter(
    PercentFormatter(100)
)

for container in ax.containers:
    labels = [
        f"{bar.get_height():.1f}%"
        for bar in container
    ]
    ax.bar_label(container, labels=labels, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "03_age_group_subscription_rate.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# 9. Job Category Analysis

print("\n========== JOB CATEGORY ANALYSIS ==========")

# Calculate customer counts and subscriptions by job
job_analysis = df.groupby("job").agg(
    total_customers=("y", "count"),
    subscribed_customers=("y", lambda x: (x == "yes").sum())
)

# Calculate subscription percentage
job_analysis["subscription_rate"] = (
    job_analysis["subscribed_customers"]
    / job_analysis["total_customers"]
) * 100

# Sort by subscription rate
job_analysis = job_analysis.sort_values(
    by="subscription_rate",
    ascending=False
)

print("\nJob Category Analysis:")
print(job_analysis.round(2))


# CHART A: Total customers by job

job_count = job_analysis.sort_values(
    by="total_customers",
    ascending=False
)

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    x=job_count["total_customers"],
    y=job_count.index,
    color="steelblue"
)

plt.title("Total Customers by Job Category")
plt.xlabel("Total Customers")
plt.ylabel("Job Category")

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "04_customers_by_job.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# CHART B: Subscription rate by job

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    x=job_analysis["subscription_rate"],
    y=job_analysis.index,
    color="seagreen"
)

plt.title("Subscription Rate by Job Category")
plt.xlabel("Subscription Rate (%)")
plt.ylabel("Job Category")

for container in ax.containers:
    labels = [
        f"{bar.get_width():.1f}%"
        for bar in container
    ]
    ax.bar_label(container, labels=labels, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "05_subscription_rate_by_job.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# 10. Education Level Analysis

print("\n========== EDUCATION LEVEL ANALYSIS ==========")

education_analysis = df.groupby("education").agg(
    total_customers=("y", "count"),
    subscribed_customers=("y", lambda x: (x == "yes").sum())
)

education_analysis["subscription_rate"] = (
    education_analysis["subscribed_customers"]
    / education_analysis["total_customers"]
) * 100

education_analysis = education_analysis.sort_values(
    by="subscription_rate",
    ascending=False
)

print("\nEducation Level Analysis:")
print(education_analysis.round(2))


# CHART A: Total customers by education

education_count = education_analysis.sort_values(
    by="total_customers",
    ascending=False
)

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    x=education_count["total_customers"],
    y=education_count.index,
    color="steelblue"
)

plt.title("Total Customers by Education Level")
plt.xlabel("Total Customers")
plt.ylabel("Education Level")

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "06_customers_by_education.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# CHART B: Subscription rate by education

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    x=education_analysis["subscription_rate"],
    y=education_analysis.index,
    color="seagreen"
)

plt.title("Subscription Rate by Education Level")
plt.xlabel("Subscription Rate (%)")
plt.ylabel("Education Level")

for container in ax.containers:
    labels = [
        f"{bar.get_width():.1f}%"
        for bar in container
    ]
    ax.bar_label(container, labels=labels, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "07_subscription_rate_by_education.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# 11. Marital Status Analysis

print("\n========== MARITAL STATUS ANALYSIS ==========")

marital_analysis = df.groupby("marital").agg(
    total_customers=("y", "count"),
    subscribed_customers=("y", lambda x: (x == "yes").sum())
)

marital_analysis["subscription_rate"] = (
    marital_analysis["subscribed_customers"]
    / marital_analysis["total_customers"]
) * 100

marital_analysis = marital_analysis.sort_values(
    by="subscription_rate",
    ascending=False
)

print("\nMarital Status Analysis:")
print(marital_analysis.round(2))


# CHART A: Total customers by marital status

marital_count = marital_analysis.sort_values(
    by="total_customers",
    ascending=False
)

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=marital_count["total_customers"],
    y=marital_count.index,
    color="steelblue"
)

plt.title("Total Customers by Marital Status")
plt.xlabel("Total Customers")
plt.ylabel("Marital Status")

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "08_customers_by_marital_status.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# CHART B: Subscription rate by marital status

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=marital_analysis["subscription_rate"],
    y=marital_analysis.index,
    color="seagreen"
)

plt.title("Subscription Rate by Marital Status")
plt.xlabel("Subscription Rate (%)")
plt.ylabel("Marital Status")

for container in ax.containers:
    labels = [
        f"{bar.get_width():.1f}%"
        for bar in container
    ]
    ax.bar_label(container, labels=labels, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "09_subscription_rate_by_marital_status.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()



# 12. Contact Method Analysis

print("\n========== CONTACT METHOD ANALYSIS ==========")

contact_analysis = df.groupby("contact").agg(
    total_customers=("y", "count"),
    subscribed_customers=("y", lambda x: (x == "yes").sum())
)

contact_analysis["subscription_rate"] = (
    contact_analysis["subscribed_customers"]
    / contact_analysis["total_customers"]
) * 100

contact_analysis = contact_analysis.sort_values(
    by="subscription_rate",
    ascending=False
)

print("\nContact Method Analysis:")
print(contact_analysis.round(2))


# CHART A: Total customers by contact method

contact_count = contact_analysis.sort_values(
    by="total_customers",
    ascending=False
)

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    x=contact_count["total_customers"],
    y=contact_count.index,
    color="steelblue"
)

plt.title("Total Customers by Contact Method")
plt.xlabel("Total Customers")
plt.ylabel("Contact Method")

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "10_customers_by_contact_method.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# CHART B: Subscription rate by contact method

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    x=contact_analysis["subscription_rate"],
    y=contact_analysis.index,
    color="seagreen"
)

plt.title("Subscription Rate by Contact Method")
plt.xlabel("Subscription Rate (%)")
plt.ylabel("Contact Method")

for container in ax.containers:
    labels = [
        f"{bar.get_width():.1f}%"
        for bar in container
    ]
    ax.bar_label(container, labels=labels, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "11_subscription_rate_by_contact_method.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()



# 13. Campaign Contact Frequency Analysis

print("\n========== CAMPAIGN FREQUENCY ANALYSIS ==========")

# Create campaign frequency groups
df["campaign_group"] = pd.cut(
    df["campaign"],
    bins=[0, 1, 2, 3, 4, 5, float("inf")],
    labels=["1 Contact", "2 Contacts", "3 Contacts",
            "4 Contacts", "5 Contacts", "6+ Contacts"]
)

# Calculate customer counts and subscription rates
campaign_analysis = df.groupby(
    "campaign_group", observed=False
).agg(
    total_customers=("y", "count"),
    subscribed_customers=("y", lambda x: (x == "yes").sum())
)

campaign_analysis["subscription_rate"] = (
    campaign_analysis["subscribed_customers"]
    / campaign_analysis["total_customers"]
) * 100

print("\nCampaign Frequency Analysis:")
print(campaign_analysis.round(2))


# Chart: Subscription rate by campaign frequency

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=campaign_analysis.index,
    y=campaign_analysis["subscription_rate"],
    color="seagreen"
)

plt.title("Subscription Rate by Campaign Contact Frequency")
plt.xlabel("Number of Contacts")
plt.ylabel("Subscription Rate (%)")

for container in ax.containers:
    labels = [
        f"{bar.get_height():.1f}%"
        for bar in container
    ]
    ax.bar_label(container, labels=labels, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "12_subscription_rate_by_campaign_frequency.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# 13. Previous Campaign Outcome Analysis

print("\n========== PREVIOUS CAMPAIGN OUTCOME ANALYSIS ==========")

# Calculate total customers and subscribed customers
poutcome_analysis = df.groupby("poutcome").agg(
    total_customers=("y", "count"),
    subscribed_customers=("y", lambda x: (x == "yes").sum())
)

# Calculate subscription percentage
poutcome_analysis["subscription_rate"] = (
    poutcome_analysis["subscribed_customers"]
    / poutcome_analysis["total_customers"]
) * 100

# Sort by subscription rate
poutcome_analysis = poutcome_analysis.sort_values(
    by="subscription_rate",
    ascending=False
)

print("\nPrevious Campaign Outcome Analysis:")
print(poutcome_analysis.round(2))


# Chart 1: Total Customers by Previous Campaign Outcome

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=poutcome_analysis.index,
    y=poutcome_analysis["total_customers"],
    color="steelblue"
)

plt.title("Total Customers by Previous Campaign Outcome")
plt.xlabel("Previous Campaign Outcome")
plt.ylabel("Total Customers")

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "13_customers_by_previous_outcome.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Chart 2: Subscription Rate by Previous Campaign Outcome

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=poutcome_analysis.index,
    y=poutcome_analysis["subscription_rate"],
    color="seagreen"
)

plt.title("Subscription Rate by Previous Campaign Outcome")
plt.xlabel("Previous Campaign Outcome")
plt.ylabel("Subscription Rate (%)")

for container in ax.containers:
    labels = [
        f"{bar.get_height():.1f}%"
        for bar in container
    ]
    ax.bar_label(container, labels=labels, padding=3)

plt.tight_layout()

plt.savefig(
    screenshot_folder / "14_subscription_rate_by_previous_outcome.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
