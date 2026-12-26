"""import pandas as pd

# Read a specific sheet by name
df = pd.read_excel('online_retail_Project.xlsx', sheet_name='Year 2010-2011')

# Display first 5 rows
print(df.head())"""



#------------------------------------
#DATA EXPLORATION
#------------------------------------
import pandas as pd

# Load dataset
df = pd.read_excel('online_retail_Project.xlsx',
                   dtype={'Customer ID': str})

# Basic exploration
print("Shape:", df.shape)
print("\nNull counts:")
print(df.isnull().sum())
print("\nDate range:")
print(df['InvoiceDate'].min(),
      df['InvoiceDate'].max())
print("\nUnique customers:",
      df['Customer ID'].nunique())
print("Countries:",
      df['Country'].nunique())