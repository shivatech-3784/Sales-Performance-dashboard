# Import the necessary libraries for data analysis and visualization.
import pandas as pd
import matplotlib.pyplot as plt

# --- 1. DATA CLEANING & PREPROCESSING ---

# Load the dataset from the CSV file.
# Note: You must first upload 'train.csv' to your Colab session.
try:
    df = pd.read_csv('train.csv')
except FileNotFoundError:
    print("Please upload the 'train.csv' file to your Colab session first.")
    # Exit the script to prevent errors.
    exit()

# Convert the date columns to the correct datetime format.
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)

# Drop rows with missing values in the 'Postal Code' column.
df.dropna(subset=['Postal Code'], inplace=True)

# Create new columns for year, month, and day of the week from the 'Order Date' column.
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.strftime('%B')
df['Day of Week'] = df['Order Date'].dt.day_name()


# --- 2. EXPLORATORY DATA ANALYSIS (EDA) & VISUALIZATIONS ---

# Visualization 1: Total Sales Over Time
# Group sales data by date to analyze trends.
sales_by_date = df.groupby('Order Date')['Sales'].sum()

plt.figure(figsize=(12, 6))
plt.plot(sales_by_date.index, sales_by_date.values, color='skyblue')
plt.title('Total Sales Over Time', fontsize=16)
plt.xlabel('Order Date', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.savefig('total_sales_over_time.png')
plt.show() # Display the plot in the notebook

# Visualization 2: Top 10 Product Sub-Categories by Sales
# Find the top 10 sub-categories and plot them.
sub_category_sales = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(14, 7))
sub_category_sales.plot(kind='bar', color='lightcoral')
plt.title('Top 10 Product Sub-Categories by Sales', fontsize=16)
plt.xlabel('Product Sub-Category', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('top_10_sub_categories.png')
plt.show()

# Visualization 3: Total Sales by Region
# Group sales by region to see geographical performance.
regional_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
regional_sales.plot(kind='bar', color='darkseagreen')
plt.title('Total Sales by Region', fontsize=16)
plt.xlabel('Region', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('sales_by_region.png')
plt.show()

# --- 3. EXPORT CLEANED DATA FOR POWER BI ---

# Save the final, cleaned DataFrame to a new CSV file.
df.to_csv('cleaned_sales_data.csv', index=False)
print("\nYour cleaned data has been saved to a new file named 'cleaned_sales_data.csv'.")
print("Download this file to your computer for use in Power BI.")