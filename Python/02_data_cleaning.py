
import pandas as pd
from pathlib import Path

# 1. Define project paths
project_folder = Path(__file__).resolve().parent.parent

data_path = project_folder / "DataSets" / "bank-additional-full.csv"

output_path = project_folder / "DataSets" / "bank_marketing_cleaned.csv"

# 2. Load original dataset
df = pd.read_csv(data_path, sep=";")

print("========== DATA CLEANING STARTED ==========")

# 3. Original dataset information
print("\nOriginal dataset shape:")
print(df.shape)

original_records = len(df)

# 4. Count duplicate records
duplicate_count = df.duplicated().sum()

print("\nDuplicate records detected:")
print(duplicate_count)

# 5. Remove exact duplicate records
df_cleaned = df.drop_duplicates().copy()

print("\nRecords after removing duplicates:")
print(len(df_cleaned))

# 6. Check missing values
print("\nMissing values:")
print(df_cleaned.isnull().sum().sum())

# 7. Count unknown values
print("\nUnknown values after cleaning:")

categorical_columns = df_cleaned.select_dtypes(
    include="object"
).columns

for column in categorical_columns:
    unknown_count = (df_cleaned[column] == "unknown").sum()

    if unknown_count > 0:
        print(f"{column}: {unknown_count}")

# 8. Save cleaned dataset
df_cleaned.to_csv(output_path, index=False)

# 9. Final summary
print("\n========== CLEANING SUMMARY ==========")

print("Original records:", original_records)
print("Duplicates removed:", duplicate_count)
print("Cleaned records:", len(df_cleaned))
print("Columns:", len(df_cleaned.columns))

print("\nCleaned dataset saved successfully!")
print("Location:", output_path)
