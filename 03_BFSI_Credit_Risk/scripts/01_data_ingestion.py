# 0. Setting Up the Environment 
import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load variables from the local .env file
load_dotenv()

# 1. DB Connection : Fetch connection string securely from env variables
database_url = os.getenv('DATABASE_URL')
if not database_url:
    raise ValueError("DATABASE_URL not found. Please check your .env file!")

engine = create_engine(database_url)

# 2. Get the directory of the current script and build the absolute path
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_file_path = os.path.join(script_dir, '..', 'data', 'raw', 'accepted_2007_to_2018Q4.csv')

print(f"Looking for file at: {os.path.abspath(csv_file_path)}")
print("Data loading has started, please wait...")

# 3. Inserting 2GB of data into SQL in chunks of 50,000 rows
chunk_size = 50000
is_first_chunk = True

# FIX: Force ALL date and text-heavy columns to be read as strings (object)
# This prevents Pandas from guessing 'double precision' for sparse columns.
forced_dtypes = {
    'issue_d': 'object',
    'earliest_cr_line': 'object',
    'last_pymnt_d': 'object',
    'next_pymnt_d': 'object',
    'last_credit_pull_d': 'object',
    'application_type': 'object',
    'loan_status': 'object',
    'verification_status': 'object',
    # --- Added to fix the "Feb-2005" float error ---
    'sec_app_earliest_cr_line': 'object',
    'hardship_start_date': 'object',
    'hardship_end_date': 'object',
    'payment_plan_start_date': 'object',
    'debt_settlement_flag_date': 'object',
    'settlement_date': 'object'
}

# 4. ETL Loop (Extract, Transform, Load)
# 4.1 Extract: Read the CSV in chunks to avoid memory overload
for chunk in pd.read_csv(csv_file_path, chunksize=chunk_size, dtype=forced_dtypes, low_memory=False):
    # 4.2 Transform: Clean the data before loading into SQL
    # CLEANING: Convert 'id' column to numeric. Text summary rows become NaN
    chunk['id'] = pd.to_numeric(chunk['id'], errors='coerce')
    
    # CLEANING: Drop rows where 'id' is NaN (filters out footers and empty rows), 33 rows were removed directly because of this line
    # Original Total Rows: 2,260,701 | After dropping NaN 'id' rows: 2,260,668
    chunk = chunk.dropna(subset=['id'])
        
    # CLEANING: Keep 'id' as integer to match SQL BIGINT structure
    chunk['id'] = chunk['id'].astype('int64')
    
    # 4.3 Load: Insert the cleaned chunk into the PostgreSQL database
    # STRATEGY: 'replace' drops the old table for chunk 1. 'append' builds on it for the rest.
    if is_first_chunk:
        chunk.to_sql(name='TableA', con=engine, if_exists='replace', index=False)
        is_first_chunk = False
        print(f"{len(chunk)} rows loaded (Table fresh-started successfully)...")
    else:
        chunk.to_sql(name='TableA', con=engine, if_exists='append', index=False)
        print(f"{len(chunk)} rows appended to SQL...")

print("Congratulations! All data has been successfully cleaned and loaded into PostgreSQL 🚀")