# 📊 End-to-End Data Analytics Portfolio

![Data Analytics Portfolio](https://img.shields.io/badge/Data%20Analytics-Portfolio-blue?style=for-the-badge&logo=github) ![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

Welcome to my data analytics portfolio. This repository houses end-to-end projects organized by **industry vertical** to demonstrate domain-focused problem solving across the full analytics spectrum—from **Descriptive & Diagnostic BI** to **Predictive Machine Learning & Prescriptive Simulation**.

---

## 🚀 Portfolio Highlights

| Project                                                           | Industry Vertical           | Analytics Scope                           | Tech Stack                                                       | Key Business Impact & Findings                                                                                                                                                                                                                          |
| :---------------------------------------------------------------- | :-------------------------- | :---------------------------------------- | :--------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **[01. E-Sports Chess Analytics](./01_E-Sports_Chess_Analysis/)** | ♟️ Tech, Media & Strategy   | **Descriptive & Diagnostic**              | Excel (Power Query), Power BI                                    | Analyzed **20,000+ games**: quantified White's first-move edge (**~50 Elo**), identified a **~35–40 move** survival convergence horizon across opening styles, isolated Blitz vs. Rapid timeout shifts, and ranked opening upset volatility.            |
| **[02. AI Credit Risk & Profitability](./02_BFSI_Credit_Risk/)**  | 🏦 BFSI (Banking & Finance) | **Diagnostic, Predictive & Prescriptive** | PostgreSQL, SQL, Python (Pandas, Scikit-Learn, XGBoost), Tableau | Processed **1,345,310 resolved loans (\$19.40B)**; benchmarked 3 classifiers (**XGBoost: 0.7138 ROC-AUC, 67.62% Recall**); built a Tableau Risk Threshold & Profit Simulator projecting **~\$4.2B** in prevented default exposure at a 20% risk cutoff. |

---

## 🔍 Featured Projects

### 1. [E-Sports Chess Analytics: Skill, Survival, Time Pressure & Upsets](./01_E-Sports_Chess_Analysis/)

- **Objective:** Move beyond surface-level win counts to diagnose how rating differentials, opening risk profiles, and clock pressure shape match outcomes.
- **Workflow:** Transformed raw Kaggle match data via **Excel Power Query** into four dedicated analytical datasets and built interactive **Power BI Desktop** reports answering four strategic questions (`Skill vs. Color`, `The Complexity Horizon`, `The Psychology of Time`, and `The Upset & Underdog`).
- **Read full case study:** [`01_E-Sports_Chess_Analysis/README.md`](./01_E-Sports_Chess_Analysis/README.md)

### 2. [AI-Driven Credit Risk & Profitability Dashboard](./02_BFSI_Credit_Risk/)

- **Objective:** Identify key drivers of loan default, score borrower default probability without data leakage, and translate model scores into actionable underwriting and pricing policies.
- **Workflow:** Ingested a ~1.55 GB LendingClub CSV into **PostgreSQL** using chunked **Python (`pandas`)**, filtered origination-time features via **SQL** (`Create_TableB.sql`), benchmarked Logistic Regression, Random Forest, and **XGBoost** in **Scikit-Learn**, and deployed an interactive **Tableau** dashboard with Dynamic Pricing tiers (7%, 11%, 16%, >30% Reject) and a live Risk Threshold simulator.
- **Read full case study:** [`02_BFSI_Credit_Risk/README.md`](./02_BFSI_Credit_Risk/README.md)

![BFSI Credit Risk Dashboard Preview](02_BFSI_Credit_Risk/dashboards/Final_Credit_Risk_Dashboard.png)

---

## 📂 Repository Structure

```text
Data-Analytics-Portfolio/
├── .gitattributes                                # Git LFS configuration for large CSVs
├── .gitignore                                    # Ignores local environments, secrets & raw data
├── LICENSE                                       # Repository license
├── README.md                                     # Main portfolio landing page
│
├── 01_E-Sports_Chess_Analysis/                   # Vertical: Tech, Media & Strategy (Excel + Power BI)
│   ├── README.md
│   ├── data/
│   │   ├── raw/
│   │   │   └── original_chess_ds.csv             # Raw Kaggle dataset (Git LFS)
│   │   └── processed/                            # 4 Power Query transformed Excel workbooks (Q1–Q4)
│   └── dashboards/                               # 4 Power BI reports (.pbix) & exported charts (.png)
│
└── 02_BFSI_Credit_Risk/                          # Vertical: BFSI (PostgreSQL + Python + Tableau)
    ├── README.md
    ├── .env.example                              # PostgreSQL connection template
    ├── requirements.txt                          # Python dependencies
    ├── sql/
    │   └── Create_TableB.sql                     # Leakage-free SQL filtering & target engineering
    ├── scripts/
    │   ├── 01_data_ingestion.py                  # Chunked CSV -> PostgreSQL (TableA)
    │   └── 02_model_training.py                  # Imputation, encoding, 3-model benchmark & scoring
    ├── data/
    │   └── processed/                            # Filtered/scored CSVs (LFS), .hyper extract & metrics
    └── dashboards/                               # Packaged Tableau workbook (.twbx), PDF & screenshots
```

---

## 🛠️ Technical Stack & Analytics Workflow

| Analytics Phase  | Primary Tools                               | Supporting Tools |
| :--------------- | :------------------------------------------ | :--------------- |
| **Descriptive**  | SQL, Power BI, Tableau                      | Excel            |
| **Diagnostic**   | Excel (Power Query), SQL, Power BI, Tableau | Python           |
| **Predictive**   | Python (Scikit-Learn, XGBoost, Pandas)      | SQL              |
| **Prescriptive** | Tableau (What-If Parameters), Python        | Power BI, Excel  |

- **Python (Data Engineering & ML):** Pandas, NumPy, Scikit-Learn, XGBoost, Matplotlib/Seaborn.
- **SQL & Databases:** PostgreSQL (pgAdmin4 / DBeaver), MySQL.
- **BI & Reporting:** Power BI Desktop (Power Query, DAX), Tableau Desktop (`.hyper` extracts, interactive parameters), Microsoft Excel (Power Query, PivotTables, Lookups).
- **Version Control & Dev Tools:** Git, Git LFS, GitHub, VS Code.

<details>
<summary><strong>📚 Industry Verticals Reference Guide (8 Core Analytics Sectors)</strong> — <em>click to expand</em></summary>

<br>

|  #  | Vertical Name                                                                  | Economic Sector Classification                      | Industries Included (ICI / GICS / ISIC)                                                               | Core Analytics Focus Areas                                                                                                  |
| :-: | :----------------------------------------------------------------------------- | :-------------------------------------------------- | :---------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------- |
|  1  | **Energy, Resources & Utilities**<br>_(Dominant: Prescriptive)_                | Primary (Mining)<br>Secondary (Power/Refining)      | Coal, Crude Oil, Natural Gas, Refining, Electricity, Renewable Energy, Water Supply, Waste Management | Demand Forecasting & Load Balancing, Predictive Maintenance, Production Optimization, Environmental Impact Analysis         |
|  2  | **Agriculture, Food & Staples**<br>_(Dominant: Descriptive)_                   | Primary (Farming)<br>Secondary (Processing)         | Fertilizers, Farming, Fishing, Forestry, Food & Beverage Processing (FMCG)                            | Yield Prediction & Crop Modeling, Cold-Chain Integrity, Commodity Price Trends, Inventory Spoilage Reduction                |
|  3  | **Heavy Manufacturing (Industry 4.0)**<br>_(Dominant: Diagnostic)_             | Secondary (Production)                              | Steel, Cement, Automotive, Aerospace, Chemicals, Machinery, Textiles                                  | Quality Control (Six Sigma / Defect Rates), OEE, Vendor Risk Management, Cycle Time Analysis, Safety Reporting              |
|  4  | **Construction & Real Estate**<br>_(Dominant: Descriptive)_                    | Secondary (Building)<br>Tertiary (Leasing/Sales)    | Infrastructure, Residential & Commercial Real Estate, PropTech, Smart Cities                          | Cost Overrun Estimation, Market Valuation & Price Indices, Rental Yield & ROI, Spatial (GIS) Analysis, Occupancy Tracking   |
|  5  | **Logistics, Trade & Consumer Services**<br>_(Dominant: Predictive)_           | Tertiary (Service & Distribution)                   | Retail, E-commerce, Wholesale, Transport (Rail/Air/Ship), Warehousing, Tourism                        | Route & Fleet Optimization, Customer Segmentation & Churn, Market Basket Analysis, Inventory Turnover & Demand Planning     |
|  6  | **BFSI (Banking, Financial Services & Insurance)**<br>_(Dominant: Predictive)_ | Tertiary (Service)<br>Quaternary (Analysis)         | Commercial Banks, Insurance, Fintech, Stock Markets, Wealth Management                                | Credit Risk Assessment & Scoring, Fraud Detection, Customer Lifetime Value (CLV), Portfolio Performance, Claims Efficiency  |
|  7  | **Healthcare & Life Sciences**<br>_(Dominant: Diagnostic)_                     | Tertiary (Care)<br>Quaternary (R&D)                 | Hospitals, Pharmaceuticals, Biotech, Medical Devices, Public Health                                   | Patient Readmission Prediction, Clinical Trial Analysis, Epidemiology Mapping, Resource Utilization, Drug Efficacy Modeling |
|  8  | **Tech, Media & Strategy**<br>_(Dominant: Descriptive / Diagnostic)_           | Quaternary (Knowledge)<br>Quinary (Decision Making) | IT Services, Telecom, Education, Media, E-Sports, Public Policy, NGOs                                 | Sentiment Analysis (NLP), User Engagement & A/B Testing, Policy Impact Assessment, Player/Team Performance Analytics        |

</details>

---

## 💻 How to Explore or Run Locally

### 1. Clone the Repository

```bash
git clone [https://github.com/sonimonish00/Data-Analytics-Portfolio.git](https://github.com/sonimonish00/Data-Analytics-Portfolio.git)
cd Data-Analytics-Portfolio
```

_(If you want to download the Git LFS-tracked CSV files, run `git lfs pull` after cloning, or use the direct download links inside each project's `README.md`.)_

### 2. Choose a Project

- **For `01_E-Sports_Chess_Analysis` (Power BI & Excel):**
  Open any `.pbix` report in `01_E-Sports_Chess_Analysis/dashboards/` with **Power BI Desktop**, or inspect the Power Query steps inside `01_E-Sports_Chess_Analysis/data/processed/*.xlsx`.
- **For `02_BFSI_Credit_Risk` (Python, PostgreSQL & Tableau):**
  ```bash
  cd 02_BFSI_Credit_Risk
  pip install -r requirements.txt
  ```
  Follow the `.env` setup and step-by-step pipeline guide in [`02_BFSI_Credit_Risk/README.md`](./02_BFSI_Credit_Risk/README.md), or open `dashboards/Credit_Risk_AI_Dashboard.twbx` directly in **Tableau Desktop**.

---

## 📫 Contact & Feedback

I am always open to feedback, analytics discussions, and collaboration opportunities:

- **GitHub:** [sonimonish00](https://github.com/sonimonish00)
- **LinkedIn:** [Monish Soni](https://www.linkedin.com/in/monishsoni/)
- **Portfolio Website:** [sonimonish00.github.io](https://sonimonish00.github.io/)
- **Email:** `sonimonish00[at]gmail[dot]com`
