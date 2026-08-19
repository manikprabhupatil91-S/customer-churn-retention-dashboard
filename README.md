# ⚡ Customer Churn, Retention & Revenue Intelligence Platform (`project1`)

A data-driven executive dashboard, predictive churn scoring engine, customer retention matrix, and revenue simulator built on the **IBM Telco Customer Churn** dataset (7,043 customer accounts).

---

## 📁 Project File Structure

All project files are saved in `project1`:

- [`index.html`](file:///C:/Users/user/.gemini/antigravity-ide/scratch/project1/index.html) - Single-page web application container with glassmorphism dark aesthetic, tabbed views, executive KPI widgets, dynamic tables, modals, and responsive controls.
- [`styles.css`](file:///C:/Users/user/.gemini/antigravity-ide/scratch/project1/styles.css) - Modern CSS design system featuring HSL color variables, micro-animations, glassmorphism card components, custom gauge styles, and metric badges.
- [`app.js`](file:///C:/Users/user/.gemini/antigravity-ide/scratch/project1/app.js) - Application logic, statistical calculations, Chart.js integrations, dynamic table filtering, modal drawer, cohort matrix generator, and what-if revenue simulator.
- [`dataset.js`](file:///C:/Users/user/.gemini/antigravity-ide/scratch/project1/dataset.js) - Processed JavaScript dataset derived from `WA_Fn-UseC_-Telco-Customer-Churn.csv` (7,043 customer records with aggregate KPIs and sampled UI records).
- [`README.md`](file:///C:/Users/user/.gemini/antigravity-ide/scratch/project1/README.md) - Project documentation and user guide.

---

## 🚀 Key Features & Intelligence Engines

### 1. Executive Intelligence Overview
- **Key Metrics**: Total Churn Rate (26.5%), Monthly Recurring Revenue at Risk ($139,130), Average Tenure (32.4 mo), and High-Risk Accounts (2,140).
- **Visual Analytics**:
  - Churn Rate by Contract Type (Month-to-Month at 42.7% vs 2-Year at 2.8%).
  - Internet Service & Tech Support churn correlation.
  - MRR Distribution (Active vs Churned customers).
  - Tenure bucket breakdown (0-12 Mo critical retention window).

### 2. Live Predictive Risk Calculator & Customer Explorer
- Real-time customer risk engine computing a 0-100 risk score based on billing contract, internet tier, tech support presence, tenure, monthly charges, and payment method.
- Immediate action recommendations (e.g. 1-Year discount offers, automated tech support enrollment).
- Dynamic customer table search with multi-tier filter dropdowns and account inspection drawers.

### 3. Cohort Retention Heatmap & Funnel Analysis
- 12-Month Cohort Matrix tracking customer drop-off month-by-month with color-coded retention intensity.
- Retention funnel tracing user lifecycle from onboarding to long-term advocates.
- Payment method vulnerability analysis (Electronic check displaying >45% churn).

### 4. What-If Revenue & Campaign ROI Simulator
- Dynamic sliders to simulate retention campaign parameters:
  - Target Month-to-Month Churn Reduction %
  - Campaign Adoption / Outreach Rate
  - Incentive Cost per Account ($/mo)
- Instant feedback on Retained Accounts, Monthly Saved MRR, Campaign ROI %, and 12-Month Revenue Curves.

### 5. Export Engine
- One-click CSV exports for filtered customer lists and High Risk account target groups.
- JSON Executive Audit file downloads.

---

## 🌐 How to Launch

1. Open `index.html` directly in any web browser, or launch a local dev server:
   ```bash
   npx -y serve C:\Users\user\.gemini\antigravity-ide\scratch\project1
   ```
2. Navigate to `http://localhost:3000` in your web browser.

> **Recommended Action**: Set `C:\Users\user\.gemini\antigravity-ide\scratch\project1` as your active workspace directory in Antigravity.
