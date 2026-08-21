-- Schema Definition for Credit Risk & Loan Default Database
-- Database Table: loans

DROP TABLE IF EXISTS loans;

CREATE TABLE loans (
    loan_id VARCHAR(20) PRIMARY KEY,
    borrower_id VARCHAR(20) NOT NULL,
    age INT,
    annual_income DECIMAL(12, 2),
    employment_length INT,
    home_ownership VARCHAR(20),
    loan_amount DECIMAL(12, 2),
    loan_term VARCHAR(20),
    interest_rate DECIMAL(5, 2),
    monthly_installment DECIMAL(10, 2),
    credit_score INT,
    credit_history_length INT,
    existing_debt DECIMAL(12, 2),
    debt_to_income_ratio DECIMAL(5, 2),
    number_of_open_accounts INT,
    previous_delinquencies INT,
    previous_defaults INT,
    loan_purpose VARCHAR(50),
    employment_status VARCHAR(50),
    application_date DATE,
    loan_status VARCHAR(50),
    default_flag INT
);
