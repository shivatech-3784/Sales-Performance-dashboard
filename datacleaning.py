# Import the pandas library.
import pandas as pd

# Load the dataset from the CSV file.
df = pd.read_csv('train.csv')

# Convert 'Order Date' and 'Ship Date' columns to datetime objects.
# We use dayfirst=True to handle the DD/MM/YYYY format.
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)

# Drop rows with missing values in the 'Postal Code' column.
df.dropna(subset=['Postal Code'], inplace=True)

# Check the new data types and non-null count to confirm the changes.
print("DataFrame Info after Cleaning:")
print(df.info())

# Show the first few rows of the cleaned data to confirm.
print("\nFirst 5 rows of the cleaned data:")
print(df.head())