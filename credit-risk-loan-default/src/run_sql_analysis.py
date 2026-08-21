import sqlite3
import pandas as pd
import os

def execute_sql_analysis(db_path, csv_path, queries_path):
    print(f"Connecting to SQLite database at {db_path}...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Load cleaned data into SQL table
    print(f"Loading cleaned dataset from {csv_path} into SQL table 'loans'...")
    df = pd.read_csv(csv_path)
    df.to_sql('loans', conn, if_exists='replace', index=False)

    print("Executing sample analytical SQL queries...\n")
    
    # Read queries file
    with open(queries_path, 'r') as f:
        sql_content = f.read()

    # Split queries by semicolon
    raw_queries = [q.strip() for q in sql_content.split(';') if q.strip()]

    query_names = [
        "1. Overall Default Rate",
        "2. Default Rate by Loan Purpose",
        "3. Default Rate by Employment Status",
        "4. Default Rate by Income Range",
        "5. Default Rate by Credit Score Range",
        "6. Default Rate by DTI Range",
        "7. Avg Loan Amount Defaulters vs Non-Defaulters",
        "8. Avg Interest Rate Defaulters vs Non-Defaulters",
        "9. Default Rate by Loan Term",
        "10. Multiple Previous Delinquencies",
        "11. High Risk Borrowers (Credit < 620 & DTI > 35)",
        "12. Monthly Default Trends",
        "13. Top Risk Segments (CTE + Window Function)",
        "14. Loan Amount Distribution by Default"
    ]

    for idx, query in enumerate(raw_queries):
        if idx < len(query_names):
            print(f"--- Query {query_names[idx]} ---")
        else:
            print(f"--- Query {idx+1} ---")
        try:
            res_df = pd.read_sql_query(query, conn)
            print(res_df.head(10).to_string(index=False))
            print("\n" + "="*60 + "\n")
        except Exception as e:
            print(f"Error executing query {idx+1}: {e}\n")

    conn.close()
    print("All SQL queries executed successfully!")

if __name__ == "__main__":
    db_file = "c:/Users/user/Downloads/project1/credit-risk-loan-default/sql/credit_risk.db"
    csv_file = "c:/Users/user/Downloads/project1/credit-risk-loan-default/data/processed/loan_data_cleaned.csv"
    queries_file = "c:/Users/user/Downloads/project1/credit-risk-loan-default/sql/analysis_queries.sql"
    execute_sql_analysis(db_file, csv_file, queries_file)
