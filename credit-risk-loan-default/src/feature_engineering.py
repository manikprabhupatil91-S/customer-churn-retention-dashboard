import pandas as pd
import numpy as np

def add_features(df):
    """
    Applies domain-specific feature engineering to the loan dataset.
    """
    df = df.copy()

    # 1. Financial Capacity Ratios
    df['income_to_loan_ratio'] = (df['annual_income'] / df['loan_amount']).round(2)
    df['monthly_income'] = (df['annual_income'] / 12.0).round(2)
    df['estimated_monthly_debt'] = (df['monthly_income'] * (df['debt_to_income_ratio'] / 100.0)).round(2)

    # 2. Credit Score Band (Industry Standard FICO Categories)
    score_bins = [0, 579, 669, 739, 799, 850]
    score_labels = ['Poor (<580)', 'Fair (580-669)', 'Good (670-739)', 'Very Good (740-799)', 'Excellent (800+)']
    df['credit_score_band'] = pd.cut(df['credit_score'], bins=score_bins, labels=score_labels, right=True)

    # 3. Debt-to-Income Band
    dti_bins = [-1, 15, 30, 40, 100]
    dti_labels = ['Low (<15%)', 'Moderate (15-30%)', 'High (30-40%)', 'Very High (>40%)']
    df['dti_band'] = pd.cut(df['debt_to_income_ratio'], bins=dti_bins, labels=dti_labels)

    # 4. Loan Amount Band
    loan_bins = [0, 10000, 25000, 100000]
    loan_labels = ['Small (<$10k)', 'Medium ($10k-$25k)', 'Large (>$25k)']
    df['loan_amount_band'] = pd.cut(df['loan_amount'], bins=loan_bins, labels=loan_labels)

    # 5. Employment Length Group
    emp_bins = [-1, 1, 5, 9, 50]
    emp_labels = ['< 2 years', '2-5 years', '6-9 years', '10+ years']
    df['employment_length_group'] = pd.cut(df['employment_length'], bins=emp_bins, labels=emp_labels)

    # 6. Previous Risk Flag
    df['previous_risk_flag'] = np.where((df['previous_defaults'] > 0) | (df['previous_delinquencies'] >= 2), 1, 0)

    return df

if __name__ == "__main__":
    path = "c:/Users/user/Downloads/project1/credit-risk-loan-default/data/processed/loan_data_cleaned.csv"
    df_clean = pd.read_csv(path)
    df_featured = add_features(df_clean)
    print("Features added successfully! New columns:")
    new_cols = [c for c in df_featured.columns if c not in df_clean.columns]
    print(new_cols)
