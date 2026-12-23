# 🏦 AI-Driven Credit Risk & Profitability Dashboard

![Python](https://img.shields.io/badge/Python-Data%20Processing-blue?style=flat&logo=python) ![XGBoost](https://img.shields.io/badge/Model-XGBoost-orange?style=flat) ![Tableau](https://img.shields.io/badge/BI-Tableau-blue?style=flat&logo=tableau) ![Status](https://img.shields.io/badge/Status-Complete-success?style=flat) ![Domain](https://img.shields.io/badge/Domain-BFSI%20%2F%20Banking-green?style=flat)

## 📌 Executive Summary

**Goal:** Answer _"Who will default?"_ and _"What credit policy should we adopt to maximize profit?"_

This project is a high-level financial analysis pipeline designed to minimize Non-Performing Assets (NPA). It goes beyond standard machine learning by not only predicting loan defaults but also recommending a specific **Risk Threshold Strategy** and **Dynamic Interest Rate Pricing** to balance risk vs. revenue.

The solution integrates **Diagnostic Analytics** (understanding root causes of default), **Predictive Modeling** (XGBoost for calculating probability of failure), and **Prescriptive Analytics** (an interactive Tableau Profit Simulator).

---

## 📸 The Final Result (Tableau Dashboard)

![Final Dashboard](dashboards/Final_Credit_Risk_Dashboard.png)

_The dashboard acts as a "Master Remote Control". By adjusting the **Risk Threshold**, business leaders can instantly see how many millions of dollars the AI model prevents from being lost to defaults._

---

## 📊 Data Source & Setup Guide

### 1. Data Download (Raw & Processed)

The original dataset is the **LendingClub Accepted Loans Dataset (2007–2018Q4)**. Due to GitHub's file size limits, the heavy CSV files are not tracked in this repository.

You can download the data using the links below and place them in their respective folders:

- **Raw Data (~1.55 GB):**
  - Download from [Kaggle: Lending Club Dataset](https://www.kaggle.com/datasets/wordsforthewise/lending-club)
  - Place it in: `data/raw/accepted_2007_to_2018Q4.csv`

- **Processed Data (Google Drive):** _(Use these if you want to skip ingestion and jump straight to Tableau or Model Training)_
  - [filtered_loans.csv](https://drive.google.com/file/d/1Td7Ym5NwvEFWGF_CYczZbsOsAAHcvmgD/view?usp=sharing) ➔ Place in `data/processed/`
  - [tableau_ready_data.csv](https://drive.google.com/file/d/10l0ZAxdyBzMBou8b2yR0MWk5xO3FYAh_/view?usp=sharing) ➔ Place in `data/processed/`

---

### 2. Environment Configuration (.env)

For security reasons, database credentials are kept out of the source code. Follow these steps to configure your local PostgreSQL connection. Make sure to create a `credit_risk_db` database in PostgreSQL using the CLI or pgAdmin4 GUI:

1. Locate the `.env.example` file in the project root directory.
2. Duplicate this file and rename the copy to exactly `.env`.
3. Open `.env` and replace the placeholder values with your actual local PostgreSQL credentials:

```text
DB_HOST=localhost
DB_PORT=5432
DB_USER=your_postgres_username
DB_PASSWORD=your_actual_password
DB_NAME=credit_risk_db
```

_(Note: The `.env` file is explicitly ignored by `.gitignore` to protect your local machine secrets.)_

---

## ⚙️ Data Pipeline & Execution Workflow

Install the required packages using `pip install -r requirements.txt`, and follow the pipeline order below:

### Step 1: Data Ingestion (`TableA`)

```bash
python ./scripts/01_data_ingestion.py
```

_Note: We bypassed native SQL import/export via pgAdmin4 because it was extremely slow for the 1.55GB raw CSV. Instead, this Python script uses `pandas` chunking to efficiently clean and push the raw data into PostgreSQL as `TableA`._

### Step 2: SQL Transformation (`TableB`)

Execute the query inside `sql/Create_TableB.sql` in your database.

- **Action:** This script drops any existing `TableB` and creates a fresh one from `TableA`.
- **Purpose:** It handles essential data filtering and critically prevents Data Leakage (removing features not available at the time of loan origination).
- **Export:** Finally, `TableB` is exported out of the database as `data/processed/filtered_loans.csv`.

### Step 3: Model Training

```bash
python ./scripts/02_model_training.py
```

This script reads `filtered_loans.csv`, engineers final features, and trains the XGBoost model.

- The training evaluation metrics and visualizations are outputted and saved as **`data/processed/TestRun-2.png`**.
- The script scores the data and generates the final **`tableau_ready_data.csv`**.

### Step 4: BI & Visualization (Tableau)

1. **Extract Generation:** `tableau_ready_data.csv` is imported into Tableau and converted into a Tableau Extract (`.hyper` file) for lightning-fast performance.
2. **Dashboard Assembly:** Individual analytical Worksheets were built and combined into the final interactive Dashboard.
3. **Deployment:** The entire project is packaged and saved as **`dashboards/Credit_Risk_AI_Dashboard.twbx`**.

---

## 🛠️ Tools & Technologies Used

| Component               | Tool / Library            | Usage                                                                              |
| ----------------------- | ------------------------- | ---------------------------------------------------------------------------------- |
| **Database**            | `PostgreSQL`, `SQL`       | Storing chunked raw data and executing structural queries via `Create_TableB.sql`. |
| **Data Processing**     | `Pandas`, `NumPy`         | Handling financial records, filtering, and avoiding DB import bottlenecks.         |
| **Predictive Modeling** | `XGBoost`, `Scikit-Learn` | Training a robust gradient boosting model for binary classification of defaults.   |
| **Data Visualization**  | `Tableau`                 | Creating `.hyper` extracts, Worksheets, and the interactive `.twbx` Dashboard.     |

---

## 🔎 The Analysis: Tri-Layer Approach

### 1️⃣ Phase 1: Diagnostic Analytics ("Why do defaults happen?")

- **Insights Engine:** We analyzed factors like FICO Score, Annual Income, and Loan Purpose.
- **Finding:** The Tableau Risk Heatmap clearly demonstrates that loans taken for "Small Business" by low-grade borrowers have the highest historical default rate (~50%+).

### 2️⃣ Phase 2: Predictive Analytics ("Who will default?")

- **The AI Engine:** An **XGBoost Classifier** was trained to score every applicant on their probability of default (0.0 to 1.0).
- **Validation:** The model successfully learned financial common sense—predicting significantly lower risk for applicants with High FICO scores and Incomes >$150k (See `TestRun-2.png` for metrics).

### 3️⃣ Phase 3: Prescriptive Analytics ("What should we do?")

- **Dynamic AI Pricing:** Categorized borrowers into Premium (7%), Standard (11%), Subprime (16%), and Reject based on predicted risk.
- **Profit Simulator:** A dynamic Tableau mechanism that calculates `Losses Prevented by AI`. By sliding the risk threshold to 20%, the bank can proactively reject high-risk applicants, potentially saving **Billions of dollars** in bad loans.

---

## 📂 Repository Structure

```text
02_BFSI_CREDIT_RISK/
├── dashboards/
│   ├── Credit_Risk_AI_Dashboard.twbx      <-- Interactive Tableau Workbook
│   ├── Final_Credit_Risk_Dashboard.pdf    <-- Static Export for reports
│   └── Final_Credit_Risk_Dashboard.png    <-- High-res dashboard image
├── data/
│   ├── processed/
│   │   ├── filtered_loans.csv             <-- Exported from TableB (Drive Link)
│   │   ├── tableau_ready_data.csv         <-- Generated by ML script (Drive Link)
│   │   ├── tableau_ready_data.hyper       <-- Tableau Extract for performance
│   │   └── TestRun-2.png                  <-- Model training output metrics
│   └── raw/                               <-- Original Kaggle dataset (Ignored in Git)
├── scripts/
│   ├── 01_data_ingestion.py               <-- Script for cleaning & loading TableA
│   └── 02_model_training.py               <-- XGBoost training & scoring script
├── sql/
│   └── Create_TableB.sql                  <-- SQL schema/transformations & filtering
├── .env.example                           <-- Template for DB credentials
├── .gitignore                             <-- Prevents pushing raw data & .env
├── README.md                              <-- Project Documentation
└── requirements.txt                       <-- Python dependencies
```

---

### 📫 Contact & Feedback

**GitHub:** [sonimonish00](https://github.com/sonimonish00)
