# Credit Risk & Loan Default Analytics

An end-to-end data analytics and machine learning project built to analyze borrower default patterns, evaluate credit risk drivers, and build predictive machine learning models to estimate loan default probabilities.

---

## 1. Project Overview

Understanding loan default risk is vital for consumer lending institutions. This project analyzes borrower application data to identify key credit risk drivers and evaluate machine learning models for default probability prediction.

The workflow spans the full analytics lifecycle:
- **Raw Data Ingestion & Cleaning**: Handling missing values, inconsistent string formatting, deduplication, and outlier filtering.
- **SQL Database Analysis**: 14 structured analytical SQL queries evaluating default rates across demographics, loan purposes, credit score tiers, and debt ratios.
- **Exploratory Data Analysis (EDA)**: Visual analysis of financial indicators and default patterns.
- **Feature Engineering**: Creating financial capacity ratios, credit bands, and prior risk indicators.
- **Predictive Machine Learning**: Training and comparing Logistic Regression and Random Forest models with emphasis on default class recall.
- **Risk Categorization**: Segmenting borrowers into Low, Medium, and High risk tiers for underwriting decisions.

---

## 2. Business Problem

Lending businesses face a direct trade-off between credit growth and loan losses:
- **Default Loss (False Negative)**: Approving a borrower who defaults leads to direct capital loss.
- **Opportunity Loss (False Positive)**: Rejecting a creditworthy applicant forfeits interest revenue.

The goal of this project is to analyze historical borrower data, isolate the primary risk drivers behind default, and build probabilistic models that help risk teams optimize underwriting thresholds.

---

## 3. Dataset Overview

The project uses a realistic lending dataset (`3,500` borrower records) structured after public credit datasets (such as LendingClub). 

| Feature Column | Description | Type / Range |
| :--- | :--- | :--- |
| `loan_id` | Unique loan identifier | String (e.g. `LN10001`) |
| `borrower_id` | Unique borrower identifier | String (e.g. `BW50001`) |
| `age` | Borrower age | Integer (21 – 69 years) |
| `annual_income` | Annual income in USD | Numeric ($18,000 – $280,000) |
| `employment_length` | Years in current employment | Integer (0 – 10+ years) |
| `home_ownership` | Residence ownership status | Categorical (`RENT`, `MORTGAGE`, `OWN`, `OTHER`) |
| `loan_amount` | Requested loan principal | Numeric ($2,000 – $35,000) |
| `loan_term` | Repayment term duration | Categorical (`36 months`, `60 months`) |
| `interest_rate` | Annual interest rate percentage | Numeric (5.50% – 28.50%) |
| `monthly_installment` | Calculated monthly payment | Numeric |
| `credit_score` | FICO credit score | Integer (450 – 850) |
| `credit_history_length` | Years of credit history | Integer (1 – 45 years) |
| `existing_debt` | Total existing outstanding debt | Numeric |
| `debt_to_income_ratio` | Debt-to-Income (DTI) ratio (%) | Numeric (0.50% – 52.00%) |
| `number_of_open_accounts` | Count of open credit lines | Integer (2 – 22) |
| `previous_delinquencies` | Past late payment count | Integer (0 – 4) |
| `previous_defaults` | Historical loan defaults count | Integer (0 – 2) |
| `loan_purpose` | Purpose of loan application | Categorical (`debt_consolidation`, `credit_card`, etc.) |
| `employment_status` | Employment category | Categorical (`Employed`, `Self-Employed`, etc.) |
| `application_date` | Date of loan application | Date (`YYYY-MM-DD`) |
| `loan_status` | Current loan disposition | Categorical (`Fully Paid`, `Charged Off`, `Late`) |
| `default_flag` | **Target Variable** | Binary (`0 = No Default`, `1 = Default`) |

---

## 4. Tools & Technologies Used

- **Python 3.10**: Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn
- **SQL / SQLite**: Database DDL schema, CTEs, Window Functions, Aggregate Functions, CASE WHEN statements
- **Jupyter Notebooks**: Step-by-step interactive workflow documentation
- **Git**: Version control

---

## 5. SQL Analytical Queries

All 14 analytical SQL queries are saved in `sql/analysis_queries.sql` and validated against an SQLite database (`sql/credit_risk.db`).

### Key SQL Highlights & Query Results

#### Query 1: Overall Default Rate
```sql
SELECT 
    COUNT(*) AS total_loans,
    SUM(default_flag) AS total_defaults,
    ROUND(AVG(default_flag) * 100, 2) AS overall_default_rate_pct
FROM loans;
```
*Result*: Overall default rate across the dataset is **38.60%** (1,351 defaults out of 3,500 loans).

#### Query 5: Default Rate by Credit Score Range
```sql
SELECT 
    CASE 
        WHEN credit_score < 580 THEN 'Poor (<580)'
        WHEN credit_score BETWEEN 580 AND 669 THEN 'Fair (580-669)'
        WHEN credit_score BETWEEN 670 AND 739 THEN 'Good (670-739)'
        WHEN credit_score BETWEEN 740 AND 799 THEN 'Very Good (740-799)'
        ELSE 'Excellent (800+)'
    END AS credit_score_band,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS default_count,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY 1
ORDER BY default_rate_pct DESC;
```
*Result Summary*:
- **Poor (<580)**: 69.32% Default Rate
- **Fair (580–669)**: 50.00% Default Rate
- **Good (670–739)**: 34.09% Default Rate
- **Very Good (740–799)**: 19.14% Default Rate
- **Excellent (800+)**: 17.74% Default Rate

#### Query 13: Top Risk Segments (CTE + Window Function)
```sql
WITH risk_segments AS (
    SELECT 
        loan_purpose,
        CASE WHEN credit_score < 650 THEN 'Low Credit (<650)' ELSE 'Mod/High Credit (650+)' END AS credit_tier,
        CASE WHEN debt_to_income_ratio > 30 THEN 'High DTI (>30%)' ELSE 'Low/Mod DTI (<=30%)' END AS dti_tier,
        COUNT(*) AS total_borrowers,
        SUM(default_flag) AS total_defaults,
        ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
    FROM loans
    GROUP BY loan_purpose, credit_tier, dti_tier
    HAVING COUNT(*) >= 30
)
SELECT loan_purpose, credit_tier, dti_tier, total_borrowers, default_rate_pct,
       DENSE_RANK() OVER (ORDER BY default_rate_pct DESC) AS risk_rank
FROM risk_segments
ORDER BY default_rate_pct DESC;
```

---

## 6. Exploratory Data Analysis (EDA) Summary

1. **Target Distribution**: Default rate is 38.60%, showing a manageable class imbalance.
2. **Credit Score**: Strong inverse relationship with default. Median score for non-defaulters is ~710, compared to ~645 for defaulters.
3. **Debt-to-Income (DTI)**: Borrowers with DTI > 30% display significantly higher default prevalence.
4. **Loan Purpose**: Small business financing, medical expenses, and debt consolidation exhibit elevated default rates.
5. **Loan Term**: 60-month loans show higher default rate (42.83%) than 36-month loans (36.83%).

---

## 7. Machine Learning Modeling & Results

We evaluated two classifiers on a 80/20 train/test split:
1. **Logistic Regression**: Linear baseline model with standard numerical scaling and one-hot encoding.
2. **Random Forest Classifier**: Non-linear ensemble model (`n_estimators=150`, `max_depth=8`).

### Performance Evaluation Comparison

| Metric | Logistic Regression | Random Forest |
| :--- | :---: | :---: |
| **Accuracy** | 0.6829 | 0.6757 |
| **Precision** | 0.6121 | 0.6201 |
| **Recall (Default Class)** | **0.4852** | 0.4111 |
| **F1-Score** | 0.5413 | 0.4944 |
| **ROC-AUC** | **0.7191** | 0.7077 |

### Why Recall Matters in Credit Risk
In credit underwriting, **Recall for the Default class (Positive class)** is critical. A False Negative (approving a borrower who defaults) results in severe charge-off losses, whereas a False Positive (rejecting a safe applicant) results only in lost interest income. Logistic Regression achieved higher default recall (**48.52%** vs 41.11%), making it more effective when pairing probability outputs with conservative thresholding.

---

## 8. Borrower Risk Categorization

Borrowers in the test set were categorized into risk tiers based on model probabilities:

| Risk Category | Probability Range | Borrower Count | Percentage (%) | Underwriting Action |
| :--- | :---: | :---: | :---: | :--- |
| **Low Risk** | $< 0.20$ | 88 | 12.57% | Fast-Track Auto Approval |
| **Medium Risk** | $0.20 - 0.50$ | 433 | 61.86% | Standard Underwriting |
| **High Risk** | $> 0.50$ | 179 | 25.57% | Manual Review / Extra Documentation |

---

## 9. Key Business Findings & Insights

1. **Credit Score Threshold**: Borrowers with credit scores below 620 exhibit default rates over 50%.
2. **Debt Burden Impact**: Higher DTI (>30%) consistently increases default risk due to tight cash buffers.
3. **Previous Risk Indicators**: Prior defaults and multiple delinquencies are strong signals of future default.
4. **Loan Duration**: Longer loan terms (60 months) carry higher default rates due to extended exposure to financial shocks.
5. **Loan Purpose Variance**: Small business and medical loans carry higher default rates than home improvement or major purchases.
6. **Income Coverage**: Higher income-to-loan ratios significantly reduce observed default rates.

---

## 10. Business Recommendations & Limitations

### Recommendations
1. **Risk-Based Pricing**: Adjust interest rates dynamically based on model-predicted probability tiers.
2. **Enhanced Document Verification**: Require bank statement verification for applicants with DTI > 30% or credit scores below 640.
3. **Decision-Support Integration**: Use model predictions as decision-support scores for underwriters rather than automatic rejection tools.
4. **Shorter Terms for High-Risk Applicants**: Encourage 36-month terms over 60-month terms for borderline applicants.

### Limitations & Fairness Considerations
- **Correlation vs. Causation**: Features like high interest rate correlate with default, but high rates themselves increase monthly burden.
- **Fairness & Bias**: Models should not be used in isolation; human oversight is necessary to ensure compliance with fair lending regulations.

---

## 11. How to Run the Project

### Prerequisites
Ensure Python 3.10+ is installed.

### Step 1: Clone Repository & Install Dependencies
```bash
git clone https://github.com/your-username/credit-risk-loan-default.git
cd credit-risk-loan-default
pip install -r requirements.txt
```

### Step 2: Generate Raw Data & Perform Data Cleaning
```bash
python src/generate_data.py
python src/data_cleaning.py
```

### Step 3: Run SQL Queries Analysis
```bash
python src/run_sql_analysis.py
```

### Step 4: Run Machine Learning Pipeline & Generate Figures
```bash
python src/generate_eda_charts.py
python src/modeling.py
```

### Step 5: Explore Notebooks
Launch Jupyter Notebook to view interactive step-by-step notebooks:
```bash
jupyter notebook notebooks/
```
