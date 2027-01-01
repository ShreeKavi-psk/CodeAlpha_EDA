
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("books_dataset.csv")

# Display first five rows
print(df.head())
# Dataset Information
print("\nDataset Information:")
print(df.info())

# Number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns)

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check duplicate book titles
print("\nDuplicate Titles:")
print(df['Title'].duplicated().sum())
# Convert Price into numeric format
df['Price'] = df['Price'].str.replace('£', '', regex=False)

df['Price'] = pd.to_numeric(df['Price'])

# Display converted prices
print("\nConverted Prices:")
print(df['Price'].head())

# Calculate price statistics
print("\nAverage Price:")
print(df['Price'].mean())

print("\nMaximum Price:")
print(df['Price'].max())

print("\nMinimum Price:")
print(df['Price'].min())

print("\nMedian Price:")
print(df['Price'].median())
# Price Distribution Graph
# Graph 1: Histogram
plt.figure(figsize=(8, 5))

sns.histplot(df['Price'], bins=20, kde=True)

plt.title("Distribution of Book Prices")
plt.xlabel("Book Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig("price_distribution.png")
plt.show()
plt.close()
plt.savefig("price_distribution.png")
# Graph 2: Bar Chart
top_books = df.nlargest(10, 'Price')

plt.figure(figsize=(10, 6))

sns.barplot(data=top_books, x='Price', y='Title')

plt.title("Top 10 Expensive Books")
plt.xlabel("Price (£)")
plt.ylabel("Book Title")

plt.tight_layout()
plt.savefig("top_10_expensive_books.png")
plt.show()
plt.close()
plt.savefig("top_10_expensive_books.png")
print("\n--- EDA FINAL FINDINGS ---")

print("Total Books:", len(df))
print("Average Price:", round(df['Price'].mean(), 2))
print("Maximum Price:", df['Price'].max())
print("Minimum Price:", df['Price'].min())
print("Median Price:", round(df['Price'].median(), 2))

print("\nTop 10 Expensive Books:")
print(top_books[['Title', 'Price']].to_string(index=False))