"""import os
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from dotenv import load_dotenv

load_dotenv()

# -------------------------------
# Step 1: Connect to MySQL
# -------------------------------
password = os.getenv("MYSQL_PASSWORD")

if password is None:
    raise ValueError("MYSQL_PASSWORD is missing in .env file")

encoded_password = quote_plus(password)

engine = create_engine(
    f"mysql+pymysql://root:{encoded_password}@localhost/ecommerce_db"
)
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

# -------------------------------
# Step 1: Connect to MySQL
# -------------------------------

# Step 1: Get MySQL credentials
host = os.getenv("MYSQL_HOST")
user = os.getenv("MYSQL_USER")
password = os.getenv("MYSQL_PASSWORD")
database = os.getenv("MYSQL_DATABASE")

if not all([host, user, password, database]):
    raise ValueError("MySQL configuration is missing in .env file")

# Step 2: Encode password
encoded_password = quote_plus(password)

# Step 3: Connect to MySQL
engine = create_engine(
    f"mysql+pymysql://{user}:{encoded_password}@{host}/{database}",
    pool_pre_ping=True
)

print("Successfully connected to MySQL!")

# -------------------------------
# Step 2: Extract data from MySQL
# -------------------------------
query = "SELECT * FROM transactions"
df = pd.read_sql(query, engine)

print("✅ Data Loaded from MySQL:", df.shape)

# -------------------------------
# Step 3: Data Preparation
# -------------------------------

# Standardize column names (safety)
df.columns = df.columns.str.strip().str.lower()

# Convert date column
df['invoicedate'] = pd.to_datetime(df['invoicedate'], errors='coerce')

# Drop invalid rows
df = df.dropna(subset=['customer_id', 'invoicedate'])

# Ensure totalprice exists
if 'totalprice' not in df.columns:
    df['totalprice'] = df['quantity'] * df['price']

# -------------------------------
# Step 4: Create RFM Table
# -------------------------------

# Reference date
reference_date = df['invoicedate'].max() + pd.Timedelta(days=1)

rfm = df.groupby('customer_id').agg({
    'invoicedate': lambda x: (reference_date - x.max()).days,  # Recency
    'invoice': 'nunique',                                   # Frequency
    'totalprice': 'sum'                                       # Monetary
}).reset_index()

rfm.columns = ['customer_id', 'recency', 'frequency', 'monetary']

print("📊 RFM Table:")
print(rfm.head())

# -------------------------------
# Step 5: RFM Scoring
# -------------------------------

# Use ranking to avoid qcut errors
rfm['r_score'] = pd.qcut(
    rfm['recency'].rank(method='first'),
    5,
    labels=[5, 4, 3, 2, 1]
)

rfm['f_score'] = pd.qcut(
    rfm['frequency'].rank(method='first'),
    5,
    labels=[1, 2, 3, 4, 5]
)

rfm['m_score'] = pd.qcut(
    rfm['monetary'].rank(method='first'),
    5,
    labels=[1, 2, 3, 4, 5]
)

# -------------------------------
# Step 6: Final RFM Score
# -------------------------------
rfm['rfm_score'] = (
    rfm['r_score'].astype(int) +
    rfm['f_score'].astype(int) +
    rfm['m_score'].astype(int)
)

print("📊 RFM Scores:")
print(rfm.head())

# -------------------------------
# Step 7: Customer Segmentation
# -------------------------------
def segment_customer(score):
    if score >= 13:
        return 'Champions'
    elif score >= 10:
        return 'Loyal Customers'
    elif score >= 7:
        return 'Potential Loyalists'
    elif score >= 5:
        return 'At Risk'
    else:
        return 'Lost Customers'

rfm['segment'] = rfm['rfm_score'].apply(segment_customer)

print("📊 Segmented Customers:")
print(rfm.head())

# -------------------------------
# Step 8: Save Results
# -------------------------------

# Save to Excel
rfm.to_excel('rfm_scored.xlsx', index=False)

# Save to CSV
rfm.to_csv('rfm_scored.csv', index=False, encoding='utf-8-sig')

# Save to MySQL
rfm.to_sql(
    'rfm_table',
    con=engine,
    if_exists='replace',
    index=False
)

print("✅ RFM analysis completed and saved!")