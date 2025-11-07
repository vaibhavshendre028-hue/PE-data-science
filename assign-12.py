import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv(r"C:\Users\Vaibhav\Downloads\global_car_list.csv")

# Ensure numeric columns are properly converted
df['price'] = pd.to_numeric(df['price'], errors='coerce')
df['year'] = pd.to_numeric(df['year'], errors='coerce')

# Drop rows with missing values in key columns (optional but helps avoid plotting errors)
df.dropna(subset=['price', 'year', 'brand', 'fuel_type'], inplace=True)

# --- 1. Line Plot ---
plt.figure(figsize=(8,6))
plt.plot(df['price'].head(20), marker='o')
plt.title("Line Plot - Price (First 20 Cars)")
plt.xlabel("Index")
plt.ylabel("Price")
plt.grid(True)
plt.show()

# --- 2. Bar Plot ---
plt.figure(figsize=(8,6))
df['brand'].value_counts().head(10).plot(kind='bar', color='skyblue')
plt.title("Bar Plot - Top 10 Brands")
plt.xlabel("Brand")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# --- 3. Histogram ---
plt.figure(figsize=(8,6))
plt.hist(df['price'], bins=20, color='green', edgecolor='black')
plt.title("Histogram - Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

# --- 4. Scatter Plot ---
plt.figure(figsize=(8,6))
plt.scatter(df['year'], df['price'], alpha=0.5, color='purple')
plt.title("Scatter Plot - Year vs Price")
plt.xlabel("Year")
plt.ylabel("Price")
plt.show()

# --- 5. Pie Chart ---
plt.figure(figsize=(8,6))
df['fuel_type'].value_counts().head(5).plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title("Pie Chart - Fuel Type Distribution")
plt.ylabel("")  # Removes the y-axis label
plt.show()

# --- 6. Horizontal Bar Plot ---
plt.figure(figsize=(8,6))
df['brand'].value_counts().head(10).plot(kind='barh', color='orange')
plt.title("Horizontal Bar Plot - Top 10 Brands")
plt.xlabel("Count")
plt.ylabel("Brand")
plt.show()

# --- 7. Box Plot ---
plt.figure(figsize=(8,6))
plt.boxplot(df['price'], vert=True, patch_artist=True, boxprops=dict(facecolor='lightblue'))
plt.title("Box Plot - Price")
plt.ylabel("Price")
plt.show()
