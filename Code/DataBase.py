"""import os
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Step 1: Load cleaned Excel file
df = pd.read_excel('cleaned_retail.xlsx')

# Step 2: Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Step 3: Get password from .env
password = os.getenv("MYSQL_PASSWORD")

if password is None:
    raise ValueError("MYSQL_PASSWORD is missing in .env file")

encoded_password = quote_plus(password)

# Step 4: Create MySQL connection
engine = create_engine(
    f"mysql+pymysql://root:{encoded_password}@localhost/ecommerce_db"
)

# Step 5: Insert into MySQL table
df.to_sql(
    'transactions',
    con=engine,
    if_exists='replace',
    index=False,
    chunksize=1000,
    method='multi'
)

print("✅ cleaned_retail.xlsx successfully stored in MySQL!")
print("CLEANED SAMPLE DATA:", df.head())
"""

import os
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from dotenv import load_dotenv

# Load environment variables
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

# Step 1: Load cleaned Excel file
file_path = PROJECT_ROOT / "Data" / "cleaned_retail.xlsx"
df = pd.read_excel(file_path)

# Step 2: Clean column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(' ', '_')
)

# Step 3: Get MySQL credentials
host = os.getenv("MYSQL_HOST")
user = os.getenv("MYSQL_USER")
password = os.getenv("MYSQL_PASSWORD")
database = os.getenv("MYSQL_DATABASE")

if not all([host, user, password, database]):
    raise ValueError("MySQL configuration is missing in .env file")

# Step 4: Encode password
encoded_password = quote_plus(password)

# Step 5: Create MySQL connection
engine = create_engine(
    f"mysql+pymysql://{user}:{encoded_password}@{host}/{database}",
    pool_pre_ping=True
)

# Step 6: Insert data into MySQL
try:
    df.to_sql(
        'transactions',
        con=engine,
        if_exists='replace',
        index=False,
        chunksize=1000,
        method='multi'
    )

    print("cleaned_retail.xlsx successfully stored in MySQL!")
    print("CLEANED SAMPLE DATA:")
    print(df.head())

finally:
    engine.dispose()