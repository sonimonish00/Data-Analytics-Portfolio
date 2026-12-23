# ♟️ E-Sports Chess Analytics: Skill, Survival, Time Pressure & Upsets

![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-F2C811?style=flat&logo=powerbi) ![Excel](https://img.shields.io/badge/Excel-Power%20Query-217346?style=flat&logo=microsoft-excel) ![Status](https://img.shields.io/badge/Status-Complete-success?style=flat)

## 📖 Executive Summary

Using a Kaggle dataset of **20,000+ online chess games**, this project applies **Descriptive and Diagnostic Analytics** in Excel (Power Query) and Power BI Desktop to answer four core strategic questions:

1. **Skill vs. Color:** How much Elo rating is White's first-move advantage actually worth?
2. **The Complexity Horizon:** Do aggressive gambits end games faster than low-risk systems, and when does opening style stop mattering?
3. **The Psychology of Time:** How does switching from Rapid to Blitz change _how_ games end (checkmate, timeout, or resignation)?
4. **The Upset & Underdog Factor:** Which specific openings generate the highest "chaos" (upset potential), and which heavily favor predictable outcomes?

---

## 🛠️ Tools & Workflow

| Stage                                   | Tool                    | Implementation                                                                                                                                                                                                                                    |
| :-------------------------------------- | :---------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Data Prep & Feature Engineering**     | **Excel (Power Query)** | Cleaned raw match records, engineered rating differentials (`Rating_Diff_White`), binned Elo gaps, categorized opening risk classes, mapped speed categories, and computed survival and chaos metrics across four dedicated analytical workbooks. |
| **Visualization & Diagnostic Analysis** | **Power BI Desktop**    | Built four focused analytical reports (`.pbix`) covering probability curves, survival analysis, 100% stacked outcome comparisons, and diverging opening-chaos rankings.                                                                           |

---

## 🔎 Key Analytical Questions & Findings

### Q1. Skill vs. Color — Quantifying the First-Move Advantage

**Question:** _At what rating gap does White's first-move advantage neutralize a skill deficit?_

![Skill vs Color](dashboards/Q1-skill-vs-color.png)

- **Method:** Plotted `White_Win_Probability` across binned Elo differentials (`Rating_Diff_White`) with a 50% win-probability benchmark.
- **Key Finding:** White reaches a **0.50 (50%) win probability at a `-50` rating differential**—meaning playing White effectively compensates for roughly a **50-point Elo disadvantage** against Black.
- **Tail Behavior:** Outside the core competitive range (below `-1000` or above `+800` Elo difference), win probabilities become noisy due to smaller sample sizes in heavily mismatched pairings.

---

### Q2. The Complexity Horizon — Opening Risk & Game Survival

**Question:** _How does opening style affect how long a game lasts before reaching a decisive outcome?_

![The Complexity Horizon](dashboards/Q2-The-Complexity-Horizon.png)

- **Method:** Modeled `Survival_Probability` across `Move_Count` (0–80 moves) segmented into three `Opening_Risk_Class` tiers: **Gambit (High Risk)**, **Standard**, and **System (Low Risk)**.
- **Key Finding:** **Low-risk System openings** sustain noticeably higher survival rates through the opening and early middlegame (around move 20, roughly **77–80%** of System games are still active compared to **~72%** for Standard and **~68%** for Gambits).
- **The Horizon Effect:** By roughly **move 35–40** (~30–35% survival), all three curves converge—indicating that once a game survives past the early tactical phase, opening risk class no longer dictates game longevity.

---

### Q3. The Psychology of Time — How Clock Pressure Changes Outcomes

**Question:** _Does faster time control lead to more checkmates, or does it primarily shift resignations into timeouts?_

![The Psychology of Time](dashboards/Q3-Psychology-of-time.png)

- **Method:** Compared normalized (`100%`) distributions of `victory_status` (`mate`, `outoftime`, `resign`) between `3. Rapid` and `2. Blitz`.
- **Key Finding:** The share of games ending in **checkmate (`mate`) remains nearly identical (~33%)** across both Rapid and Blitz.
- **Behavioral Shift:** Moving from Rapid to Blitz increases **timeout losses (`outoftime`) from ~8–9% to ~13%**, while **resignations (`resign`) drop proportionally from ~58–59% to ~54%**. Under tighter clocks, players are less likely to resign lost positions and more likely to play on hoping to flag their opponent—or get flagged themselves.

---

### Q4. The Upset & Underdog — Measuring Opening "Chaos"

**Question:** _Which openings create the highest upset volatility for underdogs, and which lock in predictable outcomes?_

![Upset and Underdog](dashboards/Q4-Upset-Underdog.png)

- **Method:** Ranked individual openings (`opening_name`) by `Average_Chaos` to separate high-upset-variance lines (positive values) from stable, favorite-friendly lines (negative values).
- **Highest-Chaos (Underdog-Friendly) Openings:**
  - _Indian Game: Reversed Chigorin Defense_ (~96%)
  - _Rubinstein Opening: Bogoljubov Defense_ (~90%)
  - _Neo-Gruenfeld Defense: Delayed Exchange Variation_ (~85%)
  - _Queen's Gambit Declined: Semi-Tarrasch Defense_ (~79%)
  - _Benoni Defense: Benoni-Indian Defense_ (~73%)
- **Lowest-Chaos (Predictable / Solid) Openings:**
  - _English Opening: Symmetrical Variation | Hedgehog_ (~ -27%)
  - _Ruy Lopez: Morphy Defense | Arkhangelsk Variation_ (~ -26%)
  - _French Defense: Tarrasch Variation | Morozevich Variation_ (~ -24%)

---

## 📂 Repository Structure

```text
01_E-Sports_Chess_Analysis/
├── README.md
├── data/
│   ├── raw/
│   │   └── original_chess_ds.csv          # Raw Kaggle dataset (tracked via Git LFS)
│   └── processed/
│       ├── Q1-skill-vs-color.xlsx         # Transformed dataset for Q1
│       ├── Q2-The-Complexity-Horizon.xlsx # Transformed dataset for Q2
│       ├── Q3-Psychology-of-time.xlsx     # Transformed dataset for Q3
│       └── Q4-The-Upset-Underdog.xlsx     # Transformed dataset for Q4
└── dashboards/
    ├── Chess_Q1_Skill_vs_Color.pbix       # Q1 Power BI report
    ├── Q1-skill-vs-color.png
    ├── Q2-The-Complexity-Horizon.pbix     # Q2 Power BI report
    ├── Q2-The-Complexity-Horizon.png
    ├── Q3-Psychology-of-time.pbix         # Q3 Power BI report
    ├── Q3-Psychology-of-time.png
    ├── Q4-Upset-Underdog.pbix             # Q4 Power BI report
    └── Q4-Upset-Underdog.png
```

---

## 🚀 How to Explore This Project

### Prerequisites

- **Microsoft Power BI Desktop** (Free) to open `.pbix` reports.
- **Microsoft Excel** to inspect the processed datasets and Power Query transformations.
- **Git LFS** if you want to pull the full raw CSV (`data/raw/original_chess_ds.csv`).

### Steps

1. Clone the repository (with `git lfs pull` to download the raw CSV).
2. Open any `.pbix` file in `dashboards/` with Power BI Desktop to interact with the visuals and tooltips.
3. Open the corresponding `.xlsx` workbook in `data/processed/` -> **Data** -> **Queries & Connections** to review the Power Query transformation steps.

---

### 📫 Contact & Feedback

- **GitHub:** [sonimonish00](https://github.com/sonimonish00)
