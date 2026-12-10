
import pandas as pd
from pathlib import Path

# 1. Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# 2. Locate the dataset
data_path = project_folder / "DataSets" / "bank-additional-full.csv"

# 3. Load the dataset
df = pd.read_csv(data_path, sep=";")

# 4. Display basic information
print("\n========== BANK MARKETING DATASET ==========")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTarget Variable Distribution:")
print(df["y"].value_counts())

print("\n========== DATASET LOADED SUCCESSFULLY ==========")


# 5. Detailed dataset inspection

print("\n========== DETAILED DATASET INSPECTION ==========")

# Check data types
print("\nColumn Data Types:")
print(df.dtypes)

# Check duplicate records
print("\nTotal Duplicate Records:")
print(df.duplicated().sum())

# Check missing values percentage
print("\nMissing Values Percentage:")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage)

# Numerical column summary
print("\nNumerical Column Statistics:")
print(df.describe())

# Categorical column summary
print("\nCategorical Column Statistics:")
print(df.describe(include="object"))

# Check unique values in categorical columns
print("\nUnique Values in Categorical Columns:")
for column in df.select_dtypes(include="object").columns:
    print(f"{column}: {df[column].unique()}")



# 6. Investigate unknown values

print("\n========== UNKNOWN VALUE ANALYSIS ==========")

categorical_columns = df.select_dtypes(include="object").columns

for column in categorical_columns:

    unknown_count = (df[column] == "unknown").sum()

    unknown_percentage = (unknown_count / len(df)) * 100

    print(f"\nColumn: {column}")
    print(f"Unknown Count: {unknown_count}")
    print(f"Unknown Percentage: {unknown_percentage:.2f}%")

print("\n========== DUPLICATE RECORD DETAILS ==========")

duplicates = df[df.duplicated(keep=False)]

print(duplicates.head(20))

print("\nTotal duplicate rows:", df.duplicated().sum())
