-- ====================================================================
-- Credit Risk & Loan Default Analytics - Analytical SQL Queries
-- Database Engine: Standard ANSI SQL (SQLite / PostgreSQL / MySQL)
-- ====================================================================

-- 1. Overall Default Rate
SELECT 
    COUNT(*) AS total_loans,
    SUM(default_flag) AS total_defaults,
    ROUND(AVG(default_flag) * 100, 2) AS overall_default_rate_pct
FROM loans;


-- 2. Default Rate by Loan Purpose
SELECT 
    loan_purpose,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS default_count,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY loan_purpose
ORDER BY default_rate_pct DESC;


-- 3. Default Rate by Employment Status
SELECT 
    employment_status,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS default_count,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY employment_status
ORDER BY default_rate_pct DESC;


-- 4. Default Rate by Income Range (Using CASE WHEN)
SELECT 
    CASE 
        WHEN annual_income < 35000 THEN 'Low (<$35k)'
        WHEN annual_income BETWEEN 35000 AND 65000 THEN 'Moderate ($35k-$65k)'
        WHEN annual_income BETWEEN 65001 AND 100000 THEN 'High ($65k-$100k)'
        ELSE 'Very High (>$100k)'
    END AS income_range,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS default_count,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY 1
ORDER BY default_rate_pct DESC;


-- 5. Default Rate by Credit-Score Range (FICO Bands)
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


-- 6. Default Rate by Debt-to-Income (DTI) Ratio Range
SELECT 
    CASE 
        WHEN debt_to_income_ratio < 15 THEN 'Low (<15%)'
        WHEN debt_to_income_ratio BETWEEN 15 AND 30 THEN 'Moderate (15-30%)'
        WHEN debt_to_income_ratio BETWEEN 30.01 AND 40 THEN 'High (30-40%)'
        ELSE 'Very High (>40%)'
    END AS dti_range,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS default_count,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY 1
ORDER BY default_rate_pct DESC;


-- 7. Average Loan Amount for Defaulters vs Non-Defaulters
SELECT 
    CASE WHEN default_flag = 1 THEN 'Default' ELSE 'No Default' END AS status,
    COUNT(*) AS borrower_count,
    ROUND(AVG(loan_amount), 2) AS avg_loan_amount,
    ROUND(MIN(loan_amount), 2) AS min_loan_amount,
    ROUND(MAX(loan_amount), 2) AS max_loan_amount
FROM loans
GROUP BY default_flag;


-- 8. Average Interest Rate for Defaulters vs Non-Defaulters
SELECT 
    CASE WHEN default_flag = 1 THEN 'Default' ELSE 'No Default' END AS status,
    COUNT(*) AS borrower_count,
    ROUND(AVG(interest_rate), 2) AS avg_interest_rate_pct,
    ROUND(MIN(interest_rate), 2) AS min_interest_rate_pct,
    ROUND(MAX(interest_rate), 2) AS max_interest_rate_pct
FROM loans
GROUP BY default_flag;


-- 9. Default Rate by Loan Term
SELECT 
    loan_term,
    COUNT(*) AS total_loans,
    SUM(default_flag) AS default_count,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY loan_term
ORDER BY default_rate_pct DESC;


-- 10. Customers with Multiple Previous Delinquencies
SELECT 
    loan_id,
    borrower_id,
    credit_score,
    previous_delinquencies,
    previous_defaults,
    loan_amount,
    default_flag
FROM loans
WHERE previous_delinquencies >= 2
ORDER BY previous_delinquencies DESC, credit_score ASC
LIMIT 20;


-- 11. High-Risk Borrowers Based on Credit Score (<620) and DTI (>35%)
SELECT 
    loan_id,
    borrower_id,
    credit_score,
    debt_to_income_ratio,
    annual_income,
    loan_amount,
    interest_rate,
    default_flag
FROM loans
WHERE credit_score < 620 AND debt_to_income_ratio > 35.0
ORDER BY debt_to_income_ratio DESC;


-- 12. Monthly Default Trends
SELECT 
    SUBSTR(application_date, 1, 7) AS application_month,
    COUNT(*) AS total_applications,
    SUM(default_flag) AS monthly_defaults,
    ROUND(AVG(default_flag) * 100, 2) AS monthly_default_rate_pct
FROM loans
GROUP BY SUBSTR(application_date, 1, 7)
ORDER BY application_month ASC;


-- 13. Top Risk Segments (CTE + Window Function ranking risk combinations)
WITH risk_segments AS (
    SELECT 
        loan_purpose,
        CASE 
            WHEN credit_score < 650 THEN 'Low Credit (<650)'
            ELSE 'Moderate/High Credit (650+)'
        END AS credit_tier,
        CASE 
            WHEN debt_to_income_ratio > 30 THEN 'High DTI (>30%)'
            ELSE 'Low/Mod DTI (<=30%)'
        END AS dti_tier,
        COUNT(*) AS total_borrowers,
        SUM(default_flag) AS total_defaults,
        ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
    FROM loans
    GROUP BY loan_purpose, credit_tier, dti_tier
    HAVING COUNT(*) >= 30
)
SELECT 
    loan_purpose,
    credit_tier,
    dti_tier,
    total_borrowers,
    total_defaults,
    default_rate_pct,
    DENSE_RANK() OVER (ORDER BY default_rate_pct DESC) AS risk_rank
FROM risk_segments
ORDER BY default_rate_pct DESC;


-- 14. Distribution of Loan Amounts by Default Status
SELECT 
    CASE 
        WHEN loan_amount < 10000 THEN 'Small (<$10k)'
        WHEN loan_amount BETWEEN 10000 AND 25000 THEN 'Medium ($10k-$25k)'
        ELSE 'Large (>$25k)'
    END AS loan_size_category,
    COUNT(*) AS total_loans,
    SUM(CASE WHEN default_flag = 1 THEN 1 ELSE 0 END) AS default_count,
    ROUND(AVG(default_flag) * 100, 2) AS default_rate_pct
FROM loans
GROUP BY 1
ORDER BY default_rate_pct DESC;
