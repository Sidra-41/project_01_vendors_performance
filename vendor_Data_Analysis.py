import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
from scipy.stats import ttest_ind
import warnings
warnings.filterwarnings("ignore")
from sqlalchemy import create_engine, inspect
engine = create_engine(
    "mysql+pymysql://root:YourPassword@localhost/project_01_vendors_performance_db"
)

inspector = inspect(engine)
tables = inspector.get_table_names()

print("Tables in database:")
print(tables)

#for EDA
pd.set_option("display.max_columns", None)
df= pd.read_sql("select * from optimized_table",engine)
print(df.head())

#Idenstify brands that needs promotional or pricing adjustments which exhibit lower sales performance but higher profit margins.
brand_summary = df.groupby('Brand').agg({
    'tot_sales_dollars': 'sum',
    'Profit_Margin': 'mean'
}).reset_index()

print(brand_summary)
low_sales_threshold = brand_summary['tot_sales_dollars'].quantile(0.15)
print(low_sales_threshold)
high_sales_threshold = brand_summary['Profit_Margin'].quantile(0.85)
print(high_sales_threshold)
# Filter brands with low sales but high profit margins
filtered_brands = brand_summary[
    (brand_summary['tot_sales_dollars'] <= low_sales_threshold) &
    (brand_summary['Profit_Margin'] >= high_sales_threshold)
]

print(filtered_brands)
filtered_brands = filtered_brands.sort_values('tot_sales_dollars')
print(filtered_brands)
# Scatter plot
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=brand_summary,
    x='tot_sales_dollars',
    y='Profit_Margin',
    color='blue',
    label="All Brands", alpha = 0.2
)
sns.scatterplot(
    data=filtered_brands,
    x='tot_sales_dollars',
    y='Profit_Margin',
    color='red',
    label="Filtered Brands"
)
# Add horizontal line for high profit margin threshold
plt.axhline(
    y=high_sales_threshold,
    color='black',
    linestyle='--',
    label='High Sales Threshold'
)
# Add vertical line for low sales threshold
plt.axvline(
    x=low_sales_threshold,
    color='black',
    linestyle='--',
    label='Low Sales Threshold'
)
plt.title("Brand Performance: Sales vs Profit Margin")
plt.xlabel("Total Sales ($)")
plt.ylabel("Profit Margin (%)")
plt.legend()
plt.grid(True)

plt.show()
#which vendors and brands demonstrate the highest sales performance?
def format_dollars(value):
    if value >= 1_000_000:
        return f"${value/1_000_000:.2f}M"
    elif value >= 1_000:
        return f"${value/1_000:.2f}K"
    else:
        return f"${value:,.2f}"


top_vendors = df.groupby("Vendor_Number")["tot_sales_dollars"].sum().nlargest(10)
print(top_vendors)
top_brands = df.groupby("Brand")["tot_sales_dollars"].sum().nlargest(10)
print(top_brands)
# Format Brand Sales for Display
top_brands_formatted = top_brands.apply(format_dollars)

print(top_brands_formatted)
#bar plots
plt.figure(figsize=(15, 6))
# Top Vendors
plt.subplot(1,2,1)
ax1 = sns.barplot(
    x=top_vendors.values,
    y=top_vendors.index,
    palette="Blues_r"
)
plt.title("Top 10 Vendors by Total Sales")
for bar in ax1.patches:
    ax1.text((bar.get_width() + bar.get_width() *0.02),
    bar.get_y() + bar.get_height() / 2,
    format_dollars(bar.get_width()),
    ha="left", va="center", fontsize=10, color="black") 

# Top Brands Bar Plot
plt.subplot(1,2,2)
ax2 = sns.barplot(
    x=top_brands.values,
    y=top_brands.index.astype(str),
    palette="Reds_r"
)
plt.title("Top 10 Brands by Total Sales")
for bar in ax2.patches:
    ax2.text((bar.get_width() + bar.get_width() *0.02),
    bar.get_y() + bar.get_height() / 2,
    format_dollars(bar.get_width()),
    ha="left", va="center", fontsize=10, color="black") 
plt.tight_layout()
plt.show()
#Which vendors contribute the most to total purchase dollars?
vendor_performance = df.groupby('Vendor_Number').agg({
    'tot_pur_dollars': 'sum',
    'Gross_Profit': 'sum',
    'tot_sales_dollars': 'sum',
}).reset_index()
print(vendor_performance)
vendor_performance['Purchase_Contribution%'] = (vendor_performance['tot_pur_dollars'] / vendor_performance['tot_pur_dollars']).sum()
print(vendor_performance)
vendor_performance = vendor_performance.sort_values(
    by='Purchase_Contribution%',
    ascending=False)
print(vendor_performance)
