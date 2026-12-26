"""import pandas as pd

# Read a specific sheet by name
df = pd.read_excel('online_retail_Project.xlsx', sheet_name='Year 2010-2011')

# Display first 5 rows
#print(df.head())
df.rename(columns={'Customer ID': 'Customer_ID'}, inplace=True)

print(df.head())
print(df.columns)"""



"""import pandas as pd

# Load dataset
df = pd.read_excel('online_retail_Project.xlsx', sheet_name='Year 2010-2011')

# -------------------------------
# 1. Remove blank Customer IDs
# -------------------------------
df = df.dropna(subset=['Customer ID'])

# -------------------------------
# 2. Remove negative or zero Quantity
# -------------------------------
df = df[df['Quantity'] > 0]

# -------------------------------
# 3. Remove zero or negative Price
# -------------------------------
df = df[df['Price'] > 0]

# -------------------------------
# 4. Remove anomalies (outliers)
# Using IQR method
# -------------------------------

# For Quantity
Q1 = df['Quantity'].quantile(0.25)
Q3 = df['Quantity'].quantile(0.75)
IQR = Q3 - Q1

df = df[(df['Quantity'] >= Q1 - 1.5 * IQR) & 
        (df['Quantity'] <= Q3 + 1.5 * IQR)]

# For Price
Q1_p = df['Price'].quantile(0.25)
Q3_p = df['Price'].quantile(0.75)
IQR_p = Q3_p - Q1_p

df = df[(df['Price'] >= Q1_p - 1.5 * IQR_p) & 
        (df['Price'] <= Q3_p + 1.5 * IQR_p)]

# -------------------------------
# 5. Create TotalPrice column
# -------------------------------
df['TotalPrice'] = df['Quantity'] * df['Price']

# -------------------------------
# 6. Reset index (clean look)
# -------------------------------
df = df.reset_index(drop=True)

# -------------------------------
# 7. Save cleaned dataset
# -------------------------------
df.to_excel('cleaned_online_retail.xlsx', index=False)

print("Data cleaning completed successfully!")
print(df.head())"""

"""
import pandas as pd

rfm_scored_data.to_csv('rfm_scored.xlsx', index=False)

print("RFM")
print(rfm_scored_data.head())
"""


from pathlib import Path
import pandas as pd

for file in Path(".").glob("*.xlsx"):
    if file.name.startswith("~$"):   # skip Excel's temporary files
        continue
    try:
        sheets = pd.read_excel(file, sheet_name=None)   # all sheets
    except Exception as error:
        print(f"Could not read {file.name} as Excel: {error}")
        continue

    for name, df in sheets.items():
        suffix = f"_{name}" if len(sheets) > 1 else ""
        output = file.with_name(f"{file.stem}{suffix}.csv")
        df.to_csv(output, index=False, encoding="utf-8-sig")
        print(f"Saved {output.name} ({len(df)} rows)")