import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output directories
os.makedirs('output', exist_ok=True)
os.makedirs('data', exist_ok=True)

def generate_raw_data():
    np.random.seed(42)
    n_samples = 1000
    
    # Generate dates
    dates = pd.date_range(start='2023-01-01', periods=n_samples)
    
    # Generate categories
    categories = np.random.choice(['Electronics', 'Clothing', 'Home', 'Toys'], size=n_samples)
    
    # Generate Sales Amount with some extreme outliers
    sales = np.random.normal(loc=150, scale=50, size=n_samples)
    sales[np.random.choice(n_samples, 20, replace=False)] = np.random.uniform(1000, 5000, 20) # Outliers
    
    # Generate Quantity with missing values
    quantity = np.random.randint(1, 10, size=n_samples).astype(float)
    quantity[np.random.choice(n_samples, 50, replace=False)] = np.nan # Missing values
    
    # Generate Customer Age with missing values and outliers
    age = np.random.normal(loc=35, scale=10, size=n_samples)
    age[np.random.choice(n_samples, 30, replace=False)] = np.nan # Missing values
    age[np.random.choice(n_samples, 10, replace=False)] = np.random.uniform(100, 150, 10) # Outliers
    
    df = pd.DataFrame({
        'Date': dates,
        'Category': categories,
        'Sales_Amount': sales,
        'Quantity': quantity,
        'Customer_Age': age
    })
    
    # Introduce duplicates
    duplicates = df.sample(n=50, random_state=42)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Shuffle
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    df.to_csv('data/raw_dataset.csv', index=False)
    print("Raw dataset generated at data/raw_dataset.csv")
    return df

def clean_data(df):
    print("\n--- Starting Data Cleaning ---")
    print(f"Initial shape: {df.shape}")
    
    # 1. Handle Duplicates
    df_clean = df.drop_duplicates()
    print(f"Shape after removing duplicates: {df_clean.shape}")
    
    # 2. Handle Missing Values
    # Impute Quantity with median
    df_clean.loc[:, 'Quantity'] = df_clean['Quantity'].fillna(df_clean['Quantity'].median())
    # Impute Customer_Age with mean
    df_clean.loc[:, 'Customer_Age'] = df_clean['Customer_Age'].fillna(df_clean['Customer_Age'].mean())
    print(f"Missing values handled. Current nulls: {df_clean.isnull().sum().sum()}")
    
    # 3. Handle Outliers (using IQR method for Sales_Amount and Customer_Age)
    for col in ['Sales_Amount', 'Customer_Age']:
        Q1 = df_clean[col].quantile(0.25)
        Q3 = df_clean[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        # Clip outliers instead of dropping to preserve data points
        df_clean.loc[:, col] = df_clean[col].clip(lower=lower_bound, upper=upper_bound)
    
    print("Outliers handled via clipping.")
    
    df_clean.to_csv('data/cleaned_dataset.csv', index=False)
    print("Cleaned dataset saved at data/cleaned_dataset.csv")
    return df_clean

def visualize_data(df):
    print("\n--- Generating Visualizations ---")
    # Set styling
    sns.set_theme(style="whitegrid")
    
    # 1. Sales Distribution (Histogram)
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Sales_Amount'], bins=30, kde=True, color='skyblue')
    plt.title('Distribution of Sales Amount')
    plt.xlabel('Sales Amount ($)')
    plt.ylabel('Frequency')
    plt.savefig('output/sales_distribution.png')
    plt.close()
    
    # 2. Sales by Category (Bar Chart)
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Category', y='Sales_Amount', data=df, estimator=sum, errorbar=None, palette='viridis')
    plt.title('Total Sales by Category')
    plt.xlabel('Category')
    plt.ylabel('Total Sales ($)')
    plt.savefig('output/sales_by_category.png')
    plt.close()
    
    # 3. Customer Age vs Sales (Scatter Plot)
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='Customer_Age', y='Sales_Amount', hue='Category', data=df, palette='Set2', alpha=0.7)
    plt.title('Customer Age vs Sales Amount')
    plt.xlabel('Customer Age')
    plt.ylabel('Sales Amount ($)')
    plt.savefig('output/age_vs_sales.png')
    plt.close()
    
    # 4. Correlation Heatmap
    plt.figure(figsize=(8, 6))
    # Select only numeric columns for correlation
    numeric_df = df.select_dtypes(include=[np.number])
    corr = numeric_df.corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", linewidths=.5)
    plt.title('Correlation Heatmap')
    plt.savefig('output/correlation_heatmap.png')
    plt.close()
    
    print("Visualizations saved in 'output/' directory.")

if __name__ == "__main__":
    print("1. Generating Raw Data (Simulating a dataset with errors)...")
    raw_df = generate_raw_data()
    
    print("\n2. Cleaning Data...")
    cleaned_df = clean_data(raw_df)
    
    print("\n3. Creating Visualizations Dashboard...")
    visualize_data(cleaned_df)
    
    print("\nProject execution complete! Check the 'data/' and 'output/' folders.")
