import os
import numpy as np
import pandas as pd

def generate_loan_dataset(num_records=3500, random_seed=42):
    np.random.seed(random_seed)

    loan_ids = [f"LN{10000 + i}" for i in range(num_records)]
    borrower_ids = [f"BW{50000 + (i % 3200)}" for i in range(num_records)]

    age = np.random.randint(21, 70, size=num_records)
    # Introduce outlier ages for realistic data cleaning
    age[15] = 145
    age[120] = -5

    annual_income = np.random.lognormal(mean=10.9, sigma=0.5, size=num_records).round(-2)
    annual_income = np.clip(annual_income, 18000, 280000)
    # Introduce outlier negative income
    annual_income[42] = -12000.0

    employment_length = np.random.choice([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], size=num_records, p=[0.1, 0.1, 0.12, 0.12, 0.1, 0.1, 0.08, 0.08, 0.07, 0.05, 0.08])
    
    home_ownership_raw = np.random.choice(
        ['RENT', 'Rent', 'rent', 'MORTGAGE', 'Mortgage', 'OWN', 'Own', 'OTHER'],
        size=num_records,
        p=[0.2, 0.15, 0.05, 0.3, 0.15, 0.1, 0.03, 0.02]
    )

    loan_amount = np.random.choice(np.arange(2000, 36000, 1000), size=num_records)
    loan_term = np.random.choice(['36 months', '60 months'], size=num_records, p=[0.7, 0.3])
    
    # Base credit score FICO (350 - 850)
    credit_score = np.random.normal(loc=685, scale=55, size=num_records).astype(int)
    credit_score = np.clip(credit_score, 450, 850)

    # Interest rate depends on credit score
    base_interest = 22.0 - (credit_score - 450) * (16.0 / 400)
    interest_rate = (base_interest + np.random.normal(0, 2.0, size=num_records)).round(2)
    interest_rate = np.clip(interest_rate, 5.5, 28.5)

    credit_history_length = np.clip((age - 18 - np.random.randint(0, 5, size=num_records)), 1, 45)

    debt_to_income_ratio = (np.random.beta(a=2, b=5, size=num_records) * 55).round(2)
    
    existing_debt = ((annual_income * (debt_to_income_ratio / 100)) + np.random.normal(0, 1000, size=num_records)).round(2)
    existing_debt = np.clip(existing_debt, 500, None)

    number_of_open_accounts = np.random.randint(2, 22, size=num_records)
    previous_delinquencies = np.random.choice([0, 1, 2, 3, 4], size=num_records, p=[0.72, 0.18, 0.06, 0.03, 0.01])
    previous_defaults = np.random.choice([0, 1, 2], size=num_records, p=[0.88, 0.10, 0.02])

    loan_purpose_raw = np.random.choice(
        ['debt_consolidation', 'DEBT_CONSOLIDATION', 'credit_card', 'Credit_Card', 'home_improvement', 'major_purchase', 'small_business', 'medical', 'other'],
        size=num_records,
        p=[0.25, 0.15, 0.15, 0.1, 0.12, 0.08, 0.06, 0.05, 0.04]
    )

    employment_status_raw = np.random.choice(
        ['Employed ', 'Employed', 'Self-Employed', 'Unemployed', 'Retired'],
        size=num_records,
        p=[0.45, 0.25, 0.15, 0.05, 0.10]
    )

    # Monthly installment formula
    term_months = np.where(loan_term == '36 months', 36, 60)
    monthly_rate = (interest_rate / 100) / 12
    monthly_installment = (loan_amount * monthly_rate * ((1 + monthly_rate) ** term_months) / (((1 + monthly_rate) ** term_months) - 1)).round(2)

    # Realistic Risk Score for target default generation
    risk_score = (
        - 0.008 * (credit_score - 650)
        + 0.04 * (debt_to_income_ratio - 20)
        + 0.08 * (interest_rate - 12)
        + 0.45 * previous_defaults
        + 0.25 * previous_delinquencies
        + 0.00003 * (loan_amount - 15000)
        - 0.000015 * (annual_income - 60000)
        + np.where(loan_term == '60 months', 0.35, 0.0)
    )
    
    prob_default = 1 / (1 + np.exp(- (risk_score - 0.5)))
    default_flag = (np.random.rand(num_records) < prob_default).astype(int)

    loan_status = np.where(default_flag == 1, 'Charged Off', 'Fully Paid')
    late_idx = np.where((default_flag == 0) & (np.random.rand(num_records) < 0.05))[0]
    loan_status[late_idx] = 'Late (31-120 days)'

    start_date = np.datetime64('2023-01-01')
    random_days = np.random.randint(0, 600, size=num_records)
    application_date = (start_date + random_days).astype(str)

    df = pd.DataFrame({
        'loan_id': loan_ids,
        'borrower_id': borrower_ids,
        'age': age,
        'annual_income': annual_income,
        'employment_length': employment_length.astype(object),
        'home_ownership': home_ownership_raw,
        'loan_amount': loan_amount,
        'loan_term': loan_term,
        'interest_rate': interest_rate,
        'monthly_installment': monthly_installment,
        'credit_score': credit_score,
        'credit_history_length': credit_history_length,
        'existing_debt': existing_debt,
        'debt_to_income_ratio': debt_to_income_ratio,
        'number_of_open_accounts': number_of_open_accounts,
        'previous_delinquencies': previous_delinquencies,
        'previous_defaults': previous_defaults,
        'loan_purpose': loan_purpose_raw,
        'employment_status': employment_status_raw,
        'application_date': application_date,
        'loan_status': loan_status,
        'default_flag': default_flag
    })

    # Introduce realistic missing values (NaNs)
    missing_emp_idx = np.random.choice(num_records, size=85, replace=False)
    df.loc[missing_emp_idx, 'employment_length'] = np.nan

    missing_inc_idx = np.random.choice(num_records, size=45, replace=False)
    df.loc[missing_inc_idx, 'annual_income'] = np.nan

    # Introduce ~12 duplicate rows
    dupes = df.iloc[:12].copy()
    df = pd.concat([df, dupes], ignore_index=True)

    return df

if __name__ == "__main__":
    output_dir = "c:/Users/user/Downloads/project1/credit-risk-loan-default/data/raw"
    os.makedirs(output_dir, exist_ok=True)
    
    df_raw = generate_loan_dataset()
    raw_path = os.path.join(output_dir, "loan_data_raw.csv")
    df_raw.to_csv(raw_path, index=False)
    print(f"Raw dataset generated successfully at {raw_path}. Shape: {df_raw.shape}")
