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
    "mysql+pymysql://root:$idr%40mysql41@localhost/project_01_vendors_performance_db"
)

inspector = inspect(engine)
tables = inspector.get_table_names()

print("Tables in database:")
print(tables)


#for EDA
pd.set_option("display.max_columns", None)
df= pd.read_sql("select * from optimized_table",engine)
print(df.head())
print(df.describe().T)
#distribution plots for numerical columns 
num_col= df.select_dtypes(include=['number']).columns
# Plot histogram for each numerical column
plt.figure(figsize=(16, 12))

for i, col in enumerate(num_col):
    plt.subplot(4, 4, i + 1)
    sns.histplot(df[col], kde=True, bins=30)
    plt.title(f"Distribution of {col}")
    plt.xlabel("")
plt.tight_layout()
plt.show()
#outlier detection with boxplots
plt.figure(figsize=(16, 12))
for i, col in enumerate(num_col):
    plt.subplot(4, 4, i + 1)
    sns.boxplot(y=df[col])
    plt.title(f"Boxplot of {col}")
plt.subplots_adjust(
    hspace=1.0,   # space between rows
    wspace=0.5    # space between columns
)
plt.show()
#filter the data 
#df= pd.read_sql("""select * from optimized_table where Gross_Profit > 0 AND  Profit_Margin > 0 AND tot_sales_quant > 0""",engine)
#print(df)
#count ploats for categorical columns
cat_col = ['Vendor_Number', 'Brand']
plt.figure(figsize=(16, 12))
for i, col in enumerate(cat_col):
    plt.subplot(1, 2, i + 1)
    sns.countplot(
        y=df[col],
        order=df[col].value_counts().index[:10]
    )
    plt.title(f"Count Plot of {col}")

plt.tight_layout()
plt.show()
#correlation heatmap
plt.figure(figsize=(16, 12))
correlation_matrix = df.corr(numeric_only=True)
heatmap = sns.heatmap(
    correlation_matrix,
    annot=True,          # Display correlation values
    fmt=".2f",           # Two decimal places
    cmap="coolwarm",     # Color palette
    linewidths=0.5,
    square=True,
    cbar=True
)
plt.title(
    "Correlation Heatmap")
plt.show()
