import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, roc_curve, classification_report
)

from feature_engineering import add_features

def run_modeling_pipeline(csv_path, output_dir="c:/Users/user/Downloads/project1/credit-risk-loan-default/outputs/figures"):
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Load Data & Apply Feature Engineering
    print("Loading clean dataset and generating features...")
    df_raw = pd.read_csv(csv_path)
    df = add_features(df_raw)

    # Define feature set & target
    target = 'default_flag'
    drop_cols = ['loan_id', 'borrower_id', 'application_date', 'loan_status', target]
    
    # Select features
    feature_cols = [col for col in df.columns if col not in drop_cols]
    
    X = df[feature_cols]
    y = df[target]

    # Categorical and Numerical column splitting
    num_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
    cat_cols = X.select_dtypes(include=['object', 'category']).columns.tolist()

    print(f"Dataset shape: {X.shape}")
    print(f"Numerical features ({len(num_cols)}): {num_cols}")
    print(f"Categorical features ({len(cat_cols)}): {cat_cols}")

    # Train/Test Split (80/20 stratified)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"Train size: {X_train.shape[0]}, Test size: {X_test.shape[0]}")

    # Preprocessor pipeline
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), num_cols),
            ('cat', OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore'), cat_cols)
        ]
    )

    # Fit preprocessor
    X_train_prep = preprocessor.fit_transform(X_train)
    X_test_prep = preprocessor.transform(X_test)

    # Get feature names after one-hot encoding
    cat_encoder = preprocessor.named_transformers_['cat']
    encoded_cat_names = cat_encoder.get_feature_names_out(cat_cols).tolist()
    all_feature_names = num_cols + encoded_cat_names

    # -------------------------------------------------------------
    # Model 1: Logistic Regression
    # -------------------------------------------------------------
    print("\n" + "="*50)
    print("Training Logistic Regression Model...")
    print("="*50)
    log_reg = LogisticRegression(max_iter=1000, random_state=42, C=1.0)
    log_reg.fit(X_train_prep, y_train)

    y_pred_log = log_reg.predict(X_test_prep)
    y_prob_log = log_reg.predict_proba(X_test_prep)[:, 1]

    log_metrics = {
        'Model': 'Logistic Regression',
        'Accuracy': accuracy_score(y_test, y_pred_log),
        'Precision': precision_score(y_test, y_pred_log),
        'Recall (Default Class)': recall_score(y_test, y_pred_log),
        'F1-Score': f1_score(y_test, y_pred_log),
        'ROC-AUC': roc_auc_score(y_test, y_prob_log)
    }

    # -------------------------------------------------------------
    # Model 2: Random Forest Classifier
    # -------------------------------------------------------------
    print("\n" + "="*50)
    print("Training Random Forest Model...")
    print("="*50)
    rf_clf = RandomForestClassifier(n_estimators=150, max_depth=8, min_samples_split=5, random_state=42)
    rf_clf.fit(X_train_prep, y_train)

    y_pred_rf = rf_clf.predict(X_test_prep)
    y_prob_rf = rf_clf.predict_proba(X_test_prep)[:, 1]

    rf_metrics = {
        'Model': 'Random Forest',
        'Accuracy': accuracy_score(y_test, y_pred_rf),
        'Precision': precision_score(y_test, y_pred_rf),
        'Recall (Default Class)': recall_score(y_test, y_pred_rf),
        'F1-Score': f1_score(y_test, y_pred_rf),
        'ROC-AUC': roc_auc_score(y_test, y_prob_rf)
    }

    # Model Comparison Table
    df_comparison = pd.DataFrame([log_metrics, rf_metrics]).round(4)
    print("\n--- MODEL PERFORMANCE COMPARISON TABLE ---")
    print(df_comparison.to_string(index=False))

    # Confusion Matrix
    print("\nLogistic Regression Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred_log))

    print("\nRandom Forest Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred_rf))

    # -------------------------------------------------------------
    # Risk Categorization (Based on Random Forest Probabilities)
    # -------------------------------------------------------------
    df_test_results = X_test.copy()
    df_test_results['actual_default'] = y_test
    df_test_results['prob_default_rf'] = y_prob_rf
    df_test_results['prob_default_log'] = y_prob_log

    def assign_risk_category(prob):
        if prob < 0.20:
            return 'Low Risk (<0.20)'
        elif prob <= 0.50:
            return 'Medium Risk (0.20-0.50)'
        else:
            return 'High Risk (>0.50)'

    df_test_results['risk_category'] = df_test_results['prob_default_rf'].apply(assign_risk_category)

    risk_dist = df_test_results['risk_category'].value_counts().reindex(
        ['Low Risk (<0.20)', 'Medium Risk (0.20-0.50)', 'High Risk (>0.50)']
    )
    risk_pct = (risk_dist / len(df_test_results) * 100).round(2)

    df_risk_summary = pd.DataFrame({
        'Risk Category': risk_dist.index,
        'Borrower Count': risk_dist.values,
        'Percentage (%)': risk_pct.values
    })
    print("\n--- BORROWER RISK CATEGORIZATION DISTRIBUTION ---")
    print(df_risk_summary.to_string(index=False))

    # -------------------------------------------------------------
    # Plotting ROC Curves & Feature Importance
    # -------------------------------------------------------------
    sns.set_theme(style="whitegrid")

    # Figure 6: ROC Curves
    fpr_log, tpr_log, _ = roc_curve(y_test, y_prob_log)
    fpr_rf, tpr_rf, _ = roc_curve(y_test, y_prob_rf)

    plt.figure(figsize=(8, 6))
    plt.plot(fpr_log, tpr_log, label=f"Logistic Regression (AUC = {log_metrics['ROC-AUC']:.3f})", color='#1f77b4', lw=2)
    plt.plot(fpr_rf, tpr_rf, label=f"Random Forest (AUC = {rf_metrics['ROC-AUC']:.3f})", color='#2ca02c', lw=2)
    plt.plot([0, 1], [0, 1], 'k--', label='Baseline Chance (AUC = 0.500)')
    plt.title('Receiver Operating Characteristic (ROC) Curve Comparison', fontsize=14, fontweight='bold', pad=12)
    plt.xlabel('False Positive Rate (1 - Specificity)', fontsize=12)
    plt.ylabel('True Positive Rate (Recall)', fontsize=12)
    plt.legend(loc='lower right', fontsize=11)
    plt.tight_layout()
    roc_fig_path = os.path.join(output_dir, '06_roc_curves.png')
    plt.savefig(roc_fig_path, dpi=300)
    plt.close()
    print(f"ROC curve chart saved to {roc_fig_path}")

    # Figure 7: Feature Importance (Random Forest)
    importances = rf_clf.feature_importances_
    df_importance = pd.DataFrame({'Feature': all_feature_names, 'Importance': importances})
    df_importance = df_importance.sort_values('Importance', ascending=False).head(15)

    plt.figure(figsize=(10, 6))
    sns.barplot(data=df_importance, x='Importance', y='Feature', palette='crest')
    plt.title('Top 15 Most Important Features - Random Forest Classifier', fontsize=14, fontweight='bold', pad=12)
    plt.xlabel('Feature Importance Weight', fontsize=12)
    plt.ylabel('Feature Name', fontsize=12)
    plt.tight_layout()
    imp_fig_path = os.path.join(output_dir, '07_feature_importance.png')
    plt.savefig(imp_fig_path, dpi=300)
    plt.close()
    print(f"Feature importance chart saved to {imp_fig_path}")

    # Logistic Regression Top Coefficients
    coefs = log_reg.coef_[0]
    df_coefs = pd.DataFrame({'Feature': all_feature_names, 'Coefficient': coefs})
    df_coefs['Abs_Coef'] = df_coefs['Coefficient'].abs()
    top_coefs = df_coefs.sort_values('Abs_Coef', ascending=False).head(10)
    print("\n--- TOP LOGISTIC REGRESSION COEFFICIENTS ---")
    print(top_coefs[['Feature', 'Coefficient']].to_string(index=False))

    return df_comparison, df_risk_summary

if __name__ == "__main__":
    csv_file = "c:/Users/user/Downloads/project1/credit-risk-loan-default/data/processed/loan_data_cleaned.csv"
    run_modeling_pipeline(csv_file)
