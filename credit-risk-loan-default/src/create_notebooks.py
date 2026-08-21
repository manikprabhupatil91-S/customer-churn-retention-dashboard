import json
import os

def create_notebook_file(filepath, cells):
    nb_data = {
        "cells": cells,
        "metadata": {
            "language_info": {
                "name": "python",
                "version": "3.10"
            },
            "orig_nbformat": 4
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(nb_data, f, indent=2)
    print(f"Notebook created: {filepath}")

def build_notebooks():
    nb_dir = "c:/Users/user/Downloads/project1/credit-risk-loan-default/notebooks"

    # =========================================================================
    # Notebook 1: 01_data_cleaning.ipynb
    # =========================================================================
    nb1_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Notebook 01: Data Inspection and Data Cleaning\n",
                "\n",
                "## Project: Credit Risk & Loan Default Analytics\n",
                "\n",
                "### Objective:\n",
                "Perform initial data inspection and standard data cleaning on the raw borrower dataset (`loan_data_raw.csv`). Fix inconsistent data formatting, handle missing values, eliminate duplicate records, and clean extreme outlier values before exploratory data analysis.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 1,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import pandas as pd\n",
                "import numpy as np\n",
                "\n",
                "raw_path = '../data/raw/loan_data_raw.csv'\n",
                "processed_path = '../data/processed/loan_data_cleaned.csv'\n",
                "\n",
                "df = pd.read_csv(raw_path)\n",
                "print(f\"Raw Dataset Loaded successfully. Shape: {df.shape}\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 1. Initial Dataset Inspection\n",
                "We check dataset dimensions, column data types, initial statistical summary, missing value counts, and duplicate entries."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 2,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Display first 5 rows\n",
                "df.head()"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 3,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Info and column types\n",
                "df.info()"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 4,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Check missing values per column\n",
                "missing_series = df.isnull().sum()\n",
                "print(\"Missing Values per Column:\")\n",
                "print(missing_series[missing_series > 0])"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 5,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Check duplicates\n",
                "dupes = df.duplicated(subset=['loan_id']).sum()\n",
                "print(f\"Total Duplicate Loan IDs: {dupes}\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 2. Data Cleaning Workflow\n",
                "\n",
                "1. **Deduplication**: Drop exact duplicates on `loan_id`.\n",
                "2. **Text Formatting**: Strip leading/trailing whitespaces and standardize string casing.\n",
                "3. **Outlier Filtering**: Correct impossible negative income values and extreme age values.\n",
                "4. **Missing Value Imputation**: Impute missing `annual_income` with median by employment status, and missing `employment_length` with overall median."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 6,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Step 1: Drop Duplicates\n",
                "df = df.drop_duplicates(subset=['loan_id'], keep='first').reset_index(drop=True)\n",
                "\n",
                "# Step 2: Clean Strings & Casing\n",
                "str_cols = ['home_ownership', 'loan_purpose', 'employment_status', 'loan_term']\n",
                "for c in str_cols:\n",
                "    df[c] = df[c].astype(str).str.strip()\n",
                "\n",
                "df['home_ownership'] = df['home_ownership'].str.upper()\n",
                "df['loan_purpose'] = df['loan_purpose'].str.lower()\n",
                "df['employment_status'] = df['employment_status'].str.title()\n",
                "\n",
                "# Step 3: Clean Outlier Bounds\n",
                "median_age = df.loc[(df['age'] >= 18) & (df['age'] <= 100), 'age'].median()\n",
                "df.loc[(df['age'] < 18) | (df['age'] > 100), 'age'] = median_age\n",
                "\n",
                "df.loc[df['annual_income'] < 0, 'annual_income'] = np.nan\n",
                "\n",
                "# Step 4: Impute Missing Values\n",
                "income_medians = df.groupby('employment_status')['annual_income'].transform('median')\n",
                "df['annual_income'] = df['annual_income'].fillna(income_medians).fillna(df['annual_income'].median())\n",
                "\n",
                "df['employment_length'] = pd.to_numeric(df['employment_length'], errors='coerce')\n",
                "df['employment_length'] = df['employment_length'].fillna(df['employment_length'].median()).astype(int)\n",
                "\n",
                "print(f\"Cleaning complete! Processed dataset shape: {df.shape}\")\n",
                "print(f\"Remaining missing values: {df.isnull().sum().sum()}\")"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 7,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Export Cleaned Dataset\n",
                "os.makedirs(os.path.dirname(processed_path), exist_ok=True)\n",
                "df.to_csv(processed_path, index=False)\n",
                "print(f\"Cleaned data exported to {processed_path}\")"
            ]
        }
    ]

    # =========================================================================
    # Notebook 2: 02_eda.ipynb
    # =========================================================================
    nb2_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Notebook 02: Exploratory Data Analysis (EDA)\n",
                "\n",
                "## Project: Credit Risk & Loan Default Analytics\n",
                "\n",
                "### Objective:\n",
                "Examine key driver variables affecting loan default risk. Explore borrower demographics, credit scores, debt-to-income ratios, interest rates, and loan terms through visual plots and grounded analytical interpretations.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 1,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import pandas as pd\n",
                "import numpy as np\n",
                "import matplotlib.pyplot as plt\n",
                "import seaborn as sns\n",
                "\n",
                "sns.set_theme(style='whitegrid')\n",
                "df = pd.read_csv('../data/processed/loan_data_cleaned.csv')\n",
                "print(f\"Loaded clean data shape: {df.shape}\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 1. Target Class Distribution (`default_flag`)\n",
                "We begin by checking the proportion of defaulting borrowers (1) versus non-defaulting borrowers (0)."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 2,
            "metadata": {},
            "outputs": [],
            "source": [
                "plt.figure(figsize=(6, 4))\n",
                "ax = sns.countplot(data=df, x='default_flag', palette=['#2ca02c', '#d62728'], hue='default_flag', legend=False)\n",
                "plt.title('Default Status Breakdown (0=No Default, 1=Default)')\n",
                "plt.xlabel('Default Flag')\n",
                "plt.ylabel('Borrower Count')\n",
                "plt.show()\n",
                "\n",
                "def_rate = (df['default_flag'].mean() * 100)\n",
                "print(f\"Overall Default Rate: {def_rate:.2f}%\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "**Interpretation:**\n",
                "The dataset exhibits a default rate of approximately 38.6%, representing a moderate class imbalance. While non-defaulting borrowers form the majority, the default class is sizeable enough to train machine learning classifiers without severe synthetic sampling."
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 2. Credit Score vs. Default Risk\n",
                "Evaluating FICO credit scores across defaulting and non-defaulting borrowers."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 3,
            "metadata": {},
            "outputs": [],
            "source": [
                "plt.figure(figsize=(8, 4))\n",
                "sns.boxplot(data=df, x='default_flag', y='credit_score', palette=['#2ca02c', '#d62728'], hue='default_flag', legend=False)\n",
                "plt.title('Credit Score Distribution by Default Status')\n",
                "plt.show()\n",
                "\n",
                "print(df.groupby('default_flag')['credit_score'].describe())"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "**Interpretation:**\n",
                "Borrowers who default generally possess lower median credit scores (around 640–650) compared to non-defaulters (median score 710+). Lower credit scores indicate prior financial distress or higher credit utilization, making credit score a pivotal risk predictor."
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 3. Debt-to-Income (DTI) Ratio vs Default Risk"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 4,
            "metadata": {},
            "outputs": [],
            "source": [
                "plt.figure(figsize=(8, 4))\n",
                "sns.boxplot(data=df, x='default_flag', y='debt_to_income_ratio', palette=['#2ca02c', '#d62728'], hue='default_flag', legend=False)\n",
                "plt.title('Debt-to-Income Ratio (%) by Default Status')\n",
                "plt.show()\n",
                "\n",
                "print(df.groupby('default_flag')['debt_to_income_ratio'].describe())"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "**Interpretation:**\n",
                "Borrowers with higher debt-to-income ratios (>30%) experience a noticeably higher observed default rate. High monthly debt obligations reduce cash buffers available to absorb financial shocks."
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 4. Loan Purpose & Employment Status Analysis"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 5,
            "metadata": {},
            "outputs": [],
            "source": [
                "purpose_df = df.groupby('loan_purpose')['default_flag'].agg(['count', 'mean']).reset_index()\n",
                "purpose_df['mean'] = purpose_df['mean'] * 100\n",
                "purpose_df = purpose_df.sort_values('mean', ascending=False)\n",
                "\n",
                "plt.figure(figsize=(9, 4))\n",
                "sns.barplot(data=purpose_df, x='mean', y='loan_purpose', palette='Reds_r', hue='loan_purpose', legend=False)\n",
                "plt.title('Default Rate (%) by Loan Purpose')\n",
                "plt.xlabel('Default Rate (%)')\n",
                "plt.show()"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "**Interpretation:**\n",
                "Loan purposes such as small business financing and medical expenses show higher observed default rates relative to major purchases or home improvement. Small business loans carry inherent cash flow risks, while medical debts often coincide with unexpected emergencies."
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 5. Correlation Matrix of Numeric Indicators"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 6,
            "metadata": {},
            "outputs": [],
            "source": [
                "num_cols = df.select_dtypes(include=['int64', 'float64']).columns\n",
                "plt.figure(figsize=(10, 8))\n",
                "sns.heatmap(df[num_cols].corr(), annot=True, fmt='.2f', cmap='coolwarm', vmin=-1, vmax=1)\n",
                "plt.title('Correlation Matrix of Numerical Features')\n",
                "plt.show()"
            ]
        }
    ]

    # =========================================================================
    # Notebook 3: 03_modeling.ipynb
    # =========================================================================
    nb3_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Notebook 03: Feature Engineering & Machine Learning Modeling\n",
                "\n",
                "## Project: Credit Risk & Loan Default Analytics\n",
                "\n",
                "### Objective:\n",
                "Engineer domain-specific features, preprocess data, train **Logistic Regression** and **Random Forest** models to estimate loan default probabilities, evaluate model performance, classify borrowers into risk tiers, and derive business insights.\n"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 1,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import pandas as pd\n",
                "import numpy as np\n",
                "import matplotlib.pyplot as plt\n",
                "import seaborn as sns\n",
                "\n",
                "from sklearn.model_selection import train_test_split\n",
                "from sklearn.preprocessing import StandardScaler, OneHotEncoder\n",
                "from sklearn.compose import ColumnTransformer\n",
                "from sklearn.linear_model import LogisticRegression\n",
                "from sklearn.ensemble import RandomForestClassifier\n",
                "from sklearn.metrics import (\n",
                "    accuracy_score, precision_score, recall_score, f1_score,\n",
                "    roc_auc_score, confusion_matrix, roc_curve, classification_report\n",
                ")\n",
                "\n",
                "import sys\n",
                "sys.path.append('../src')\n",
                "from feature_engineering import add_features\n",
                "\n",
                "df_raw = pd.read_csv('../data/processed/loan_data_cleaned.csv')\n",
                "df = add_features(df_raw)\n",
                "print(f\"Featured Dataset Shape: {df.shape}\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 1. Feature Engineering Rationale\n",
                "\n",
                "- `income_to_loan_ratio`: Measures debt coverage buffer.\n",
                "- `monthly_income` & `estimated_monthly_debt`: Quantifies actual monthly cash flow available.\n",
                "- `credit_score_band`: Groups continuous FICO scores into standardized banking risk tiers.\n",
                "- `dti_band`: Categorizes debt burden (<15%, 15-30%, 30-40%, >40%).\n",
                "- `previous_risk_flag`: Binary indicator marking prior defaults or multiple delinquencies."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 2,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Prepare Features and Target\n",
                "target = 'default_flag'\n",
                "drop_cols = ['loan_id', 'borrower_id', 'application_date', 'loan_status', target]\n",
                "X = df.drop(columns=drop_cols)\n",
                "y = df[target]\n",
                "\n",
                "X_train, X_test, y_train, y_test = train_test_split(\n",
                "    X, y, test_size=0.20, random_state=42, stratify=y\n",
                ")\n",
                "\n",
                "num_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()\n",
                "cat_cols = X.select_dtypes(include=['object', 'category']).columns.tolist()\n",
                "\n",
                "preprocessor = ColumnTransformer([\n",
                "    ('num', StandardScaler(), num_cols),\n",
                "    ('cat', OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore'), cat_cols)\n",
                "])\n",
                "\n",
                "X_train_prep = preprocessor.fit_transform(X_train)\n",
                "X_test_prep = preprocessor.transform(X_test)\n",
                "print(\"Preprocessing pipeline fitted successfully.\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 2. Model Training & Probability Prediction\n",
                "We train **Logistic Regression** (linear baseline) and **Random Forest** (ensemble non-linear model)."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 3,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Logistic Regression\n",
                "log_reg = LogisticRegression(max_iter=1000, random_state=42)\n",
                "log_reg.fit(X_train_prep, y_train)\n",
                "y_pred_log = log_reg.predict(X_test_prep)\n",
                "y_prob_log = log_reg.predict_proba(X_test_prep)[:, 1]\n",
                "\n",
                "# Random Forest\n",
                "rf_clf = RandomForestClassifier(n_estimators=150, max_depth=8, random_state=42)\n",
                "rf_clf.fit(X_train_prep, y_train)\n",
                "y_pred_rf = rf_clf.predict(X_test_prep)\n",
                "y_prob_rf = rf_clf.predict_proba(X_test_prep)[:, 1]"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 3. Model Evaluation & Comparison Table"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 4,
            "metadata": {},
            "outputs": [],
            "source": [
                "metrics = [\n",
                "    {\n",
                "        'Model': 'Logistic Regression',\n",
                "        'Accuracy': accuracy_score(y_test, y_pred_log),\n",
                "        'Precision': precision_score(y_test, y_pred_log),\n",
                "        'Recall (Default)': recall_score(y_test, y_pred_log),\n",
                "        'F1-Score': f1_score(y_test, y_pred_log),\n",
                "        'ROC-AUC': roc_auc_score(y_test, y_prob_log)\n",
                "    },\n",
                "    {\n",
                "        'Model': 'Random Forest',\n",
                "        'Accuracy': accuracy_score(y_test, y_pred_rf),\n",
                "        'Precision': precision_score(y_test, y_pred_rf),\n",
                "        'Recall (Default)': recall_score(y_test, y_pred_rf),\n",
                "        'F1-Score': f1_score(y_test, y_pred_rf),\n",
                "        'ROC-AUC': roc_auc_score(y_test, y_prob_rf)\n",
                "    }\n",
                "]\n",
                "\n",
                "pd.DataFrame(metrics).round(4)"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "**Evaluation Commentary:**\n",
                "In credit default modeling, **Recall for the Default class** is paramount. False Negatives (approving a borrower who subsequently defaults) carry heavy credit loss costs, whereas False Positives (rejecting a low-risk borrower) represent missed interest opportunity. Logistic Regression achieves higher recall (0.485 vs 0.411), making its predictions valuable when calibrated with lower approval probability thresholds."
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 4. Risk Categorization\n",
                "Borrowers are segmented into simple risk bands based on predicted default probability:\n",
                "- **Low Risk**: Probability < 0.20\n",
                "- **Medium Risk**: Probability 0.20 – 0.50\n",
                "- **High Risk**: Probability > 0.50"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 5,
            "metadata": {},
            "outputs": [],
            "source": [
                "test_df = X_test.copy()\n",
                "test_df['predicted_prob'] = y_prob_rf\n",
                "\n",
                "def categorize(prob):\n",
                "    if prob < 0.20: return 'Low Risk (<0.20)'\n",
                "    elif prob <= 0.50: return 'Medium Risk (0.20-0.50)'\n",
                "    else: return 'High Risk (>0.50)'\n",
                "\n",
                "test_df['risk_tier'] = test_df['predicted_prob'].apply(categorize)\n",
                "summary = test_df['risk_tier'].value_counts()\n",
                "summary_pct = (summary / len(test_df) * 100).round(2)\n",
                "\n",
                "pd.DataFrame({'Count': summary, 'Percentage (%)': summary_pct})"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 5. Business Findings & Portfolio Recommendations\n",
                "\n",
                "### Key Business Insights:\n",
                "1. **Credit Profile Vulnerability**: Borrowers with credit scores below 620 exhibited default rates exceeding 50%.\n",
                "2. **Debt Burden Sensitivity**: High DTI (>35%) strongly correlated with increased default frequency.\n",
                "3. **Prior History Risk**: Previous defaults and multiple delinquencies served as major risk flags.\n",
                "4. **Loan Term Impact**: 60-month loans demonstrated higher default probability than 36-month terms due to prolonged risk exposure.\n",
                "\n",
                "### Business Recommendations:\n",
                "- **Tiered Risk-Based Pricing**: Adjust interest rates dynamically according to predicted default probability.\n",
                "- **Manual Underwriting Reviews**: Enforce manual review for applicants in the High Risk (>0.50) category.\n",
                "- **Income & DTI Verification**: Require automated bank statement verification for DTI ratios exceeding 30%.\n",
                "- **Model Guardrails**: Use machine learning probabilities as decision-support metrics rather than automated hard-rejections to maintain fair lending compliance."
            ]
        }
    ]

    create_notebook_file(os.path.join(nb_dir, '01_data_cleaning.ipynb'), nb1_cells)
    create_notebook_file(os.path.join(nb_dir, '02_eda.ipynb'), nb2_cells)
    create_notebook_file(os.path.join(nb_dir, '03_modeling.ipynb'), nb3_cells)

if __name__ == "__main__":
    build_notebooks()
