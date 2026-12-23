# 🏦 AI-Driven Credit Risk & Profitability Dashboard

![Python](https://img.shields.io/badge/Python-Data%20Processing-blue?style=flat&logo=python) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-SQL-336791?style=flat&logo=postgresql) ![XGBoost](https://img.shields.io/badge/Model-XGBoost-orange?style=flat) ![Tableau](https://img.shields.io/badge/BI-Tableau-E97627?style=flat&logo=tableau) ![Status](https://img.shields.io/badge/Status-Complete-success?style=flat) ![Domain](https://img.shields.io/badge/Domain-BFSI%20%2F%20Banking-green?style=flat)

## 📌 Executive Summary

**Goal:** Answer _"Who will default?"_ and _"What credit approval and pricing policy maximizes portfolio protection?"_

This end-to-end credit risk pipeline analyzes **1,345,310 resolved LendingClub loans** representing **\$19.40B** in funded volume and a **20.0% historical default rate**. Built across **PostgreSQL, Python (Scikit-Learn & XGBoost), and Tableau**, the solution connects three analytical layers:

1. **Diagnostic Analytics:** Pinpointing how FICO score, income bracket, credit grade, and loan purpose drive historical default rates.
2. **Predictive Modeling:** Benchmarking Logistic Regression, Random Forest, and XGBoost on origination-time features to estimate each borrower's probability of default (`risk_score`).
3. **Prescriptive Analytics:** Deploying an interactive Tableau **Risk Threshold & Profit Simulator** alongside a **Dynamic Interest Rate Pricing** framework to quantify prevented losses under different underwriting policies.

---

## 📸 Final Result (Tableau Dashboard)

![Final Credit Risk Dashboard](dashboards/Final_Credit_Risk_Dashboard.png)

| Portfolio KPI                                          | Value                                                      |
| :----------------------------------------------------- | :--------------------------------------------------------- |
| **Total Loans Processed**                              | `1,345,310` (resolved loans: `Fully Paid` / `Charged Off`) |
| **Total Loan Volume**                                  | `$19.40B`                                                  |
| **Historical Default Rate**                            | `20.0%`                                                    |
| **Simulated Losses Prevented (at 20% Risk Threshold)** | `~$4.2B` across Grades A–G                                 |

_The dashboard serves as an interactive underwriting control panel: adjusting the **Risk Threshold** updates approval decisions and recalculates `Losses Prevented by AI` across every credit grade._

---

## 🔎 Tri-Layer Analysis & Key Findings

### 1️⃣ Diagnostic Analytics ("Why do defaults happen?")

- **FICO & Income Signals:** Average AI predicted default risk declines consistently as average FICO scores rise (from >40% around 660 down toward ~15% around 800–820) and steadily drops across higher annual income brackets (`<$50k` through `>$150k`).
- **Risk Heatmap (Loan Purpose × Grade):**
  - Default rates escalate sharply from Grade A to Grade G across nearly all loan purposes.
  - **`small_business`** carries the highest default rate among top-tier borrowers (Grade A: **12.3%**) and rises to **50.7%** in Grade G.
  - Within Grade G, the highest historical default rates appear in **`vacation` (61.8%)**, **`renewable_energy` (58.8%)**, **`debt_consolidation` (51.4%)**, **`car` (50.9%)**, and **`small_business` (50.7%)**.
  - The lowest historical default segments appear in Grade A **`wedding` (4.9%)**, **`car` (5.1%)**, and **`home_improvement` (5.4%)**.

---

### 2️⃣ Predictive Modeling ("Who will default?")

Three binary classification models were evaluated on a **stratified 80/20 train/test split** using class-imbalance weighting (`class_weight='balanced'` for Logistic Regression and Random Forest; `scale_pos_weight` for XGBoost) to prioritize catching defaulters:

| Model                            | ROC-AUC Score | Recall (Defaulters Caught) | Status                 |
| :------------------------------- | :-----------: | :------------------------: | :--------------------- |
| **XGBoost Classifier**           |  **0.7138**   |         **67.62%**         | 🏆 Selected Best Model |
| **Logistic Regression** (Scaled) |    0.7052     |           67.45%           | Baseline               |
| **Random Forest Classifier**     |    0.6866     |           29.95%           | Benchmarked            |

![Model Training & Evaluation Output](data/processed/TestRun-2.png)

- **Model Selection:** **XGBoost** achieved the highest ROC-AUC (**0.7138**) and highest Recall (**67.62%**) and was selected to score the dataset (`risk_score`) for Tableau.

---

### 3️⃣ Prescriptive Analytics ("What policy should we adopt?")

- **Dynamic AI Pricing Tiers:** Borrowers are mapped to risk-adjusted interest rate bands based on predicted risk:
  - **7%** — Premium (Low Risk)
  - **11%** — Standard (Medium Risk)
  - **16%** — Subprime (High Risk)
  - **>30%** — Reject
- **What-If Profit Simulator (20% Risk Threshold):** Filtering out applications above the 20% predicted-risk threshold prevents approximately **\$4.2B** in historical default exposure—concentrated most heavily in middle credit grades (**Grade C: \$1.3B**, **Grade D: \$1.0B**, **Grade B: \$0.7B**, **Grade E: \$0.7B**, **Grade F: \$0.3B**, **Grade A: \$0.1B**, **Grade G: \$0.1B**).

---

## ⚙️ Data Pipeline & Execution Workflow

Install Python dependencies via `pip install -r requirements.txt`, then run the pipeline in order:

### Step 1: Chunked Data Ingestion (`TableA`)

```bash
python ./scripts/01_data_ingestion.py
```

- Native pgAdmin4 CSV import proved too slow for the ~1.55 GB raw file. This script uses chunked `pandas` reads to load raw records efficiently into PostgreSQL as `"TableA"`.

### Step 2: SQL Filtering & Leakage Prevention (`TableB`)

Run `sql/Create_TableB.sql` against your `credit_risk_db` database:

- Filters strictly to resolved outcomes (`loan_status IN ('Fully Paid', 'Charged Off')`) and encodes the binary target `loan_default` (`0` = Fully Paid, `1` = Charged Off).
- Prevents **data leakage** by retaining only origination-time attributes (`loan_amnt`, `term`, `int_rate`, `annual_inc`, `dti`, `grade`, `purpose`, `emp_length`) and engineering `fico_avg = (fico_range_high + fico_range_low) / 2`.
- Export `"TableB"` to `data/processed/filtered_loans.csv`.

### Step 3: Preprocessing, Model Benchmarking & Scoring

```bash
python ./scripts/02_model_training.py
```

- Handles missing values (median imputation for numeric columns; `'Unknown'` for categoricals).
- Engineers `income_to_loan = annual_inc / loan_amnt` and applies one-hot encoding (`drop_first=True`) with regex column-name sanitization for XGBoost.
- Runs a stratified 80/20 split, scales features via `StandardScaler` for Logistic Regression, benchmarks all three classifiers, and exports the scored dataset to **`data/processed/tableau_ready_data.csv`**.

### Step 4: Tableau Extract & Dashboard Packaging

1. Import `data/processed/tableau_ready_data.csv` into Tableau and convert it to a `.hyper` extract for fast interactive filtering.
2. Open **`dashboards/Credit_Risk_AI_Dashboard.twbx`** (packaged workbook with embedded data) to explore the full dashboard and adjust the Risk Threshold parameter.

---

## 📊 Data Source & Environment Setup

### 1. Data Download

The source dataset is the **LendingClub Accepted Loans Dataset (2007–2018Q4)**. The full CSV files are tracked via Git LFS pointers in this repository; if you download the repo as a ZIP or prefer direct downloads, use the links below:

- **Raw Data (~1.55 GB):**
  - Download from [Kaggle: Lending Club Dataset](https://www.kaggle.com/datasets/wordsforthewise/lending-club)
  - Place in: `data/raw/accepted_2007_to_2018Q4.csv`
- **Processed Data (Google Drive — skip ingestion and jump straight to training or Tableau):**
  - [filtered_loans.csv](https://drive.google.com/file/d/1Td7Ym5NwvEFWGF_CYczZbsOsAAHcvmgD/view?usp=sharing) ➔ `data/processed/filtered_loans.csv`
  - [tableau_ready_data.csv](https://drive.google.com/file/d/10l0ZAxdyBzMBou8b2yR0MWk5xO3FYAh_/view?usp=sharing) ➔ `data/processed/tableau_ready_data.csv`

### 2. PostgreSQL Environment Configuration (`.env`)

Create a `credit_risk_db` database locally, duplicate `.env.example` as `.env` inside `02_BFSI_Credit_Risk/`, and fill in your credentials:

```text
DB_HOST=localhost
DB_PORT=5432
DB_USER=your_postgres_username
DB_PASSWORD=your_actual_password
DB_NAME=credit_risk_db
```

_(Note: `.env` is ignored by `.gitignore` so local credentials are never committed.)_

---

## 🛠️ Tools & Technologies

| Layer                | Tool / Library            | Purpose                                                                                          |
| :------------------- | :------------------------ | :----------------------------------------------------------------------------------------------- |
| **Database & SQL**   | `PostgreSQL`, `SQL`       | Chunked raw storage (`TableA`) and leakage-free target/feature extraction (`Create_TableB.sql`). |
| **Data Engineering** | `Python`, `Pandas`        | Chunked ingestion, imputation, `income_to_loan` feature engineering, and encoding.               |
| **Machine Learning** | `XGBoost`, `Scikit-Learn` | Stratified train/test split, scaling, imbalance weighting, and 3-model benchmarking.             |
| **BI & Simulation**  | `Tableau Desktop`         | `.hyper` extract optimization, KPI cards, Risk Heatmap, Dynamic Pricing, and Profit Simulator.   |

---

## 📂 Repository Structure

```text
02_BFSI_Credit_Risk/
├── dashboards/
│   ├── screenshots/                                       # Individual worksheet visuals
│   │   ├── 1 - FICO vs AI Risk.png
│   │   ├── 2 - KPI Cards.png
│   │   ├── 3 - Risk Heatmap (Loan Purpose).png
│   │   ├── 4 - Income vs Risk.png
│   │   ├── 5 - AI Pricing Model (Dynamic interest-rate).png
│   │   └── 6 - what-if profit sims (20% risk-threshold).png
│   ├── Credit_Risk_AI_Dashboard.twbx                      # Interactive packaged Tableau workbook
│   ├── Final_Credit_Risk_Dashboard.pdf                    # Static PDF export
│   └── Final_Credit_Risk_Dashboard.png                    # Full dashboard preview image
├── data/
│   └── processed/
│       ├── filtered_loans.csv                             # Exported from TableB (LFS / Drive)
│       ├── tableau_ready_data.csv                         # Scored dataset for Tableau (LFS / Drive)
│       ├── tableau_ready_data.hyper                       # Tableau Hyper extract
│       └── TestRun-2.png                                  # Model training & evaluation output
├── scripts/
│   ├── 01_data_ingestion.py                               # Chunked CSV -> PostgreSQL (TableA)
│   └── 02_model_training.py                               # Preprocessing, benchmarking & scoring
├── sql/
│   └── Create_TableB.sql                                  # Leakage-free SQL transformation
├── .env.example                                           # Local PostgreSQL config template
├── .gitignore                                             # Ignores local secrets & raw data
├── README.md                                              # Project documentation
└── requirements.txt                                       # Python dependencies
```

---

## 🔭 Future Improvements

- **Probability Calibration:** Because `scale_pos_weight` shifts raw XGBoost probabilities upward to boost defaulter recall, applying Platt scaling or isotonic calibration (`CalibratedClassifierCV`) would map `risk_score` directly to true default probabilities for sharper pricing cutoffs.
- **Leakage-Free Preprocessing Pipeline:** Wrapping median imputation and one-hot encoding inside a Scikit-Learn `ColumnTransformer` / `Pipeline` fitted strictly on training folds (and scoring out-of-fold predictions for Tableau) would harden the ML workflow for production deployment.

---

### 📫 Contact & Feedback

- **GitHub:** [sonimonish00](https://github.com/sonimonish00)
