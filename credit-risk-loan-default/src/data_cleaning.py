import os
import pandas as pd
import numpy as np

def clean_loan_data(raw_csv_path, processed_csv_path):
    print(f"Loading raw dataset from {raw_csv_path}...")
    df = pd.read_csv(raw_csv_path)
    initial_shape = df.shape
    print(f"Initial raw data shape: {initial_shape}")

    # 1. Deduplication
    duplicate_count = df.duplicated(subset=['loan_id']).sum()
    print(f"Found {duplicate_count} duplicate loan records. Dropping duplicates...")
    df = df.drop_duplicates(subset=['loan_id'], keep='first').reset_index(drop=True)

    # 2. Whitespace stripping & Casing Standardization
    str_cols = ['home_ownership', 'loan_purpose', 'employment_status', 'loan_term']
    for col in str_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()

    df['home_ownership'] = df['home_ownership'].str.upper()
    df['loan_purpose'] = df['loan_purpose'].str.lower()
    df['employment_status'] = df['employment_status'].str.title()

    # 3. Clean Outliers / Invalid Numeric Bounds
    # Age invalid bounds (< 18 or > 100)
    median_age = df.loc[(df['age'] >= 18) & (df['age'] <= 100), 'age'].median()
    invalid_age_mask = (df['age'] < 18) | (df['age'] > 100)
    print(f"Fixing {invalid_age_mask.sum()} invalid age values with median age ({median_age})...")
    df.loc[invalid_age_mask, 'age'] = median_age

    # Annual income negative values
    invalid_inc_mask = df['annual_income'] < 0
    print(f"Fixing {invalid_inc_mask.sum()} negative annual income records...")
    df.loc[invalid_inc_mask, 'annual_income'] = np.nan

    # 4. Handle Missing Values (Imputation)
    # Annual income missing -> median by employment_status
    income_medians = df.groupby('employment_status')['annual_income'].transform('median')
    df['annual_income'] = df['annual_income'].fillna(income_medians)
    df['annual_income'] = df['annual_income'].fillna(df['annual_income'].median())

    # Employment length missing -> median employment length
    df['employment_length'] = pd.to_numeric(df['employment_length'], errors='coerce')
    emp_median = df['employment_length'].median()
    missing_emp_count = df['employment_length'].isnull().sum()
    print(f"Imputing {missing_emp_count} missing employment length values with median ({emp_median})...")
    df['employment_length'] = df['employment_length'].fillna(emp_median)

    # 5. Type Conversions
    df['age'] = df['age'].astype(int)
    df['employment_length'] = df['employment_length'].astype(int)
    df['credit_score'] = df['credit_score'].astype(int)
    df['application_date'] = pd.to_datetime(df['application_date'])

    # Verify final shape and missing counts
    print(f"Cleaned dataset shape: {df.shape}")
    print(f"Remaining null values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")

    # Export cleaned dataset
    os.makedirs(os.path.dirname(processed_csv_path), exist_ok=True)
    df.to_csv(processed_csv_path, index=False)
    print(f"Cleaned dataset successfully saved to {processed_csv_path}")
    return df

if __name__ == "__main__":
    raw_path = "c:/Users/user/Downloads/project1/credit-risk-loan-default/data/raw/loan_data_raw.csv"
    processed_path = "c:/Users/user/Downloads/project1/credit-risk-loan-default/data/processed/loan_data_cleaned.csv"
    clean_loan_data(raw_path, processed_path)
