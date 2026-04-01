import pandas as pd
import csv

# ===== Method 1: Using Pandas (Recommended) =====
print("=== Pandas Method ===")

# Read the entire CSV file
df = pd.read_csv('data.csv')

# Display first few rows
print("First 5 rows:")
print(df.head())

# Get specific column
print("\nSpecific column:")
print(df['column_name'])

# Filter rows based on condition
print("\nFiltered data:")
filtered = df[df['column_name'] > 100]
print(filtered)

# Get specific columns
subset = df[['col1', 'col2', 'col3']]
print("\nSubset of columns:")
print(subset)

# Get summary statistics
print("\nSummary statistics:")
print(df.describe())

# Save filtered data to new CSV
filtered.to_csv('filtered_output.csv', index=False)
print("\nFiltered data saved to 'filtered_output.csv'")


# ===== Method 2: Using CSV module =====
print("\n=== CSV Module Method ===")

# Read CSV file
print("\nReading CSV file:")
with open('data.csv', 'r') as file:
    csv_reader = csv.DictReader(file)
    for row in csv_reader:
        print(row)


# ===== Quick Examples =====
print("\n=== Quick Examples ===")

# Count total rows
df = pd.read_csv('data.csv')
print(f"Total rows: {len(df)}")

# Get specific rows
print("\nFirst row:")
print(df.iloc[0])

# Group by column
print("\nGrouped data:")
grouped = df.groupby('category').sum()
print(grouped)
