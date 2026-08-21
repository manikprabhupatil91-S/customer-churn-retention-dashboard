import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from feature_engineering import add_features

def generate_eda_plots(csv_path, output_dir="c:/Users/user/Downloads/project1/credit-risk-loan-default/outputs/figures"):
    os.makedirs(output_dir, exist_ok=True)
    df = pd.read_csv(csv_path)
    df = add_features(df)
    
    sns.set_theme(style="whitegrid")

    # 1. Target Distribution
    plt.figure(figsize=(6, 5))
    ax = sns.countplot(data=df, x='default_flag', palette=['#2ca02c', '#d62728'], hue='default_flag', legend=False)
    plt.title('Loan Default Distribution (0 = Non-Default, 1 = Default)', fontsize=13, fontweight='bold', pad=10)
    plt.xlabel('Default Status', fontsize=11)
    plt.ylabel('Borrower Count', fontsize=11)
    plt.xticks([0, 1], ['No Default (0)', 'Default (1)'])
    
    total = len(df)
    for p in ax.patches:
        height = p.get_height()
        pct = (height / total) * 100
        ax.annotate(f'{height:,}\n({pct:.1f}%)', (p.get_x() + p.get_width() / 2., height / 2),
                    ha='center', va='center', fontsize=11, color='white', fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '01_default_distribution.png'), dpi=300)
    plt.close()

    # 2. Credit Score vs Default
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x='default_flag', y='credit_score', palette=['#2ca02c', '#d62728'], hue='default_flag', legend=False)
    plt.title('Credit Score Distribution by Default Status', fontsize=13, fontweight='bold', pad=10)
    plt.xlabel('Default Status', fontsize=11)
    plt.ylabel('Credit Score (FICO)', fontsize=11)
    plt.xticks([0, 1], ['No Default', 'Default'])
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '02_credit_score_vs_default.png'), dpi=300)
    plt.close()

    # 3. DTI vs Default
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x='default_flag', y='debt_to_income_ratio', palette=['#2ca02c', '#d62728'], hue='default_flag', legend=False)
    plt.title('Debt-to-Income (DTI) Ratio by Default Status', fontsize=13, fontweight='bold', pad=10)
    plt.xlabel('Default Status', fontsize=11)
    plt.ylabel('Debt-to-Income Ratio (%)', fontsize=11)
    plt.xticks([0, 1], ['No Default', 'Default'])
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '03_dti_vs_default.png'), dpi=300)
    plt.close()

    # 4. Income & Interest Rate vs Default (Subplots)
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    sns.boxplot(ax=axes[0], data=df, x='default_flag', y='annual_income', palette=['#2ca02c', '#d62728'], hue='default_flag', legend=False)
    axes[0].set_title('Annual Income by Default Status', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Default Status', fontsize=11)
    axes[0].set_ylabel('Annual Income ($)', fontsize=11)
    axes[0].set_xticklabels(['No Default', 'Default'])

    sns.boxplot(ax=axes[1], data=df, x='default_flag', y='interest_rate', palette=['#2ca02c', '#d62728'], hue='default_flag', legend=False)
    axes[1].set_title('Interest Rate by Default Status', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Default Status', fontsize=11)
    axes[1].set_ylabel('Interest Rate (%)', fontsize=11)
    axes[1].set_xticklabels(['No Default', 'Default'])

    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '04_income_interest_vs_default.png'), dpi=300)
    plt.close()

    # 5. Correlation Heatmap
    num_cols = df.select_dtypes(include=['int64', 'float64']).columns
    corr = df[num_cols].corr()

    plt.figure(figsize=(12, 10))
    sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', vmin=-1, vmax=1, linewidths=0.5, cbar_kws={'shrink': 0.8})
    plt.title('Correlation Matrix of Numerical Features', fontsize=14, fontweight='bold', pad=12)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '05_correlation_heatmap.png'), dpi=300)
    plt.close()

    print("All EDA charts generated and saved successfully!")

if __name__ == "__main__":
    csv_file = "c:/Users/user/Downloads/project1/credit-risk-loan-default/data/processed/loan_data_cleaned.csv"
    generate_eda_plots(csv_file)
