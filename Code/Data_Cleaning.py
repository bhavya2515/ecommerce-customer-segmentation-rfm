"""import pandas as pd

df = pd.read_excel('online_retail_Project.xlsx', sheet_name='Year 2010-2011')

# 1. Drop missing CustomerIDs
df = df.dropna(subset=['CustomerID'])

# 2. Remove cancellations (InvoiceNo = C...)
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

# 3. Remove invalid rows
df = df[(df['Quantity']  > 0) & (df['UnitPrice'] > 0)]

# 4. Drop exact duplicates
df = df.drop_duplicates()

# 5. Parse dates & add TotalPrice
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

df['TotalPrice'] = (df['Quantity'] * df['UnitPrice'])

print("Clean rows:", df.shape[0])
df.to_excel('cleaned_retail.xlsx',
           index=False)
print("Cleaned dataset is:",df.head())"""



import pandas as pd

df = pd.read_excel('online_retail_Project.xlsx', sheet_name='Year 2010-2011')

# 1. Drop missing CustomerIDs
df = df.dropna(subset=['Customer ID'])

# 2. Remove cancellations (InvoiceNo starting with 'C')
df = df[~df['Invoice'].astype(str).str.startswith('C')]

# 3. Remove invalid rows
df = df[(df['Quantity'] > 0) & (df['Price'] > 0)]

# 4. Drop exact duplicates
df = df.drop_duplicates()

# 5. Parse dates & add TotalPrice
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['TotalPrice'] = df['Quantity'] * df['Price']

# 6. Save cleaned dataset
df.to_excel('cleaned_retail.xlsx', index=False)

# 7. Display results
print("✅ Clean rows:", df.shape[0])
print("📊 Sample data:")
print(df.head())

print(df.columns)

