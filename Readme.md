# ReconcileIQ

An end-to-end data quality and reconciliation pipeline that ingests real-world e-commerce data from multiple sources, detects cross-system discrepancies using machine learning, and surfaces findings on a live Power BI executive dashboard.

---

## The Problem

Companies running on multiple systems — ERP, CRM, Warehouse, Finance — constantly face data mismatches:

- Sales report says ₹12,45,000 — Finance says ₹12,31,000
- Inventory says 1,200 units sold — Sales says 1,250
- Nobody knows which number is correct

Data analysts spend hours manually comparing Excel sheets and SQL tables. This platform automates that entire process.

---

## What It Does

- Ingests data from MySQL and Excel files simultaneously
- Detects missing records across Sales, Finance, and Warehouse systems
- Flags amount mismatches with difference amount, percentage, and severity
- Finds near-duplicate customer records using fuzzy string matching
- Detects anomalous transaction amounts using Isolation Forest
- Generates plain-English AI explanations for every flagged issue
- Outputs everything to a live Power BI dashboard connected directly to MySQL

---

## Dashboard Preview

### OverView
![Dashboard Page 1](screenshots/dashboard_page1.png)

### Trends
![Dashboard Page 2](screenshots/dashboard_page2.png)

### Views
![Dashboard Page 3](screenshots/dashboard_page3.png)

---

## Tech Stack

| Layer             | Technology                          |
| ----------------- | ----------------------------------- |
| Language          | Python 3.13                         |
| Database          | MySQL 8.x                           |
| Data Processing   | Pandas, NumPy                       |
| ORM / DB Bridge   | SQLAlchemy, PyMySQL                 |
| Fuzzy Matching    | RapidFuzz                           |
| Anomaly Detection | Scikit-learn (Isolation Forest)     |
| Excel Handling    | OpenPyXL                            |
| Dashboard         | Power BI Desktop                    |
| Data Source       | Kaggle API (Olist + AdventureWorks) |

---

## Dataset

This project uses two real-world public datasets:

**Olist Brazilian E-Commerce** — 99,441 orders across 7 tables including orders, payments, customers, products, sellers, and reviews. Real reconciliation gaps exist between payment amounts and order item totals.

**AdventureWorks (Maven Analytics)** — 10 tables covering sales across 2015–2017, returns, products, customers, and territories. Returns data creates natural Finance vs Sales discrepancies.

Both datasets are downloaded automatically via the Kaggle API during setup.

---

## Project Structure

```
reconciliation-platform/
│
├── config.py                          # DB credentials — never commit
├── requirements.txt                   # All dependencies
├── .gitignore
├── README.md
│
├── phase1_data/                       # Data ingestion
│   ├── 01_download_data.py            # Kaggle API → raw CSVs
│   ├── 02_load_to_mysql.py            # CSVs → 17 MySQL tables
│   ├── 03_prepare_reconciliation.py   # Build 4 reconciliation views
│   ├── 04_export_excel.py             # Export Sales / Finance / Warehouse xlsx
│   ├── data/                          # Raw CSVs — gitignored
│   └── exports/                       # Generated Excel files
│
├── phase2_engine/                     # Reconciliation logic
│   ├── utils.py                       # Shared DB connection + logger
│   ├── 01_load_sources.py             # Read MySQL + Excel into DataFrames
│   ├── 02_exact_matching.py           # Flag missing order IDs
│   ├── 03_value_comparison.py         # Detect amount mismatches
│   └── 04_write_issues.py             # Write all flags → data_quality_issues
│
├── phase3_ai/                         # AI / ML layer
│   ├── 01_fuzzy_matching.py           # Customer name deduplication
│   ├── 02_anomaly_detection.py        # Isolation Forest on amounts
│   ├── 03_missing_detection.py        # Cross-system orphan records
│   ├── 04_explanation_engine.py       # Plain-English issue summaries
│   ├── 05_ai_suggestions.py           # Merge/fix recommendations
│   └── models/                        # Saved .pkl files — gitignored
│
├── phase4_powerbi/                    # Power BI layer
│   ├── 01_data_quality_score.sql      # Quality % per department
│   ├── 02_error_trend_view.sql        # Monthly error counts
│   ├── 03_duplicate_summary.sql       # Top duplicate customers
│   ├── 04_freshness_check.sql         # Dataset age tracking
│   ├── 05_executive_summary.sql       # Top-level KPI view
│   └── dashboard.pbix                 # Power BI file
```

---

## Setup & Installation

### Prerequisites

- Python 3.10+
- MySQL 8.x installed locally
- Power BI Desktop (Windows)
- Kaggle account with API token

### Step 1 — Clone the repository

```bash
git clone https://github.com/yourusername/reconciliation-platform.git
cd reconciliation-platform
```

### Step 2 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3 — Set up Kaggle API token

1. Go to [kaggle.com](https://www.kaggle.com) → Settings → API → Create New Token
2. Download `kaggle.json`
3. Place it at `C:\Users\YourName\.kaggle\kaggle.json`

### Step 4 — Configure MySQL credentials

Create `config.py` in the project root:

```python
DB_USER     = "root"
DB_PASSWORD = "your_mysql_password"
DB_HOST     = "localhost"
DB_NAME     = "reconciliation_db"
```

Create the database in MySQL Workbench:

```sql
CREATE DATABASE reconciliation_db;
```

### Step 5 — Run the pipeline

Run each phase in order:

```bash
# Phase 1 — Data ingestion
python phase1_data/01_download_data.py
python phase1_data/02_load_to_mysql.py
python phase1_data/03_prepare_reconciliation.py
python phase1_data/04_export_excel.py

# Phase 2 — Reconciliation engine
python phase2_engine/04_write_issues.py

# Phase 3 — AI layer
python phase3_ai/01_fuzzy_matching.py
python phase3_ai/02_anomaly_detection.py
python phase3_ai/03_missing_detection.py
python phase3_ai/04_explanation_engine.py
python phase3_ai/05_ai_suggestions.py
```

### Step 6 — Set up Power BI

1. Run all SQL files in `phase4_powerbi/` in MySQL Workbench
2. Install MySQL Connector/NET from [dev.mysql.com](https://dev.mysql.com/downloads/connector/net/)
3. Open `phase4_powerbi/dashboard.pbix` in Power BI Desktop
4. Connect to `localhost` / `reconciliation_db` with your MySQL credentials
5. Click Refresh

---

## How It Works

### Phase 1 — Data Ingestion

Downloads Olist and AdventureWorks datasets from Kaggle. Loads all 17 CSV files into MySQL as raw tables. Builds 4 reconciliation views — Sales, Finance, Warehouse, and Customer master — that represent what each department in a company would report. Exports these as Excel files to simulate real department uploads.

### Phase 2 — Reconciliation Engine

Reads from both MySQL and Excel simultaneously using Pandas. Performs exact matching on `order_id` to find records missing across systems. Joins Sales and Finance on order ID to calculate amount differences, percentage variance, and assigns severity (CRITICAL / HIGH / MEDIUM / LOW). All findings are written to the `data_quality_issues` table.

### Phase 3 — AI / ML Layer

Uses RapidFuzz to find near-duplicate customer names that deterministic matching misses — for example "Rahul Sharma" vs "Rahul S." or "Sara Khan" vs "Sara K." Trains an Isolation Forest model on transaction amounts to flag statistical outliers — orders that are abnormally large or small relative to the distribution. Generates plain-English explanations for each issue so non-technical stakeholders can understand what went wrong and what to do about it.

### Phase 4 — Power BI Dashboard

Connects directly to MySQL views — no Excel exports, no stale data. Five SQL views pre-aggregate the data inside the database so the dashboard stays fast regardless of record volume. Three dashboard pages: Executive Overview (KPI cards + quality score), Error Trends (line chart + severity slicer), and Drill-through Detail (full filterable issues table).

---

## Sample Output

Example rows from `data_quality_issues`:

| order_id | issue_type         | severity | source  | difference | confidence | description                                                         |
| -------- | ------------------ | -------- | ------- | ---------- | ---------- | ------------------------------------------------------------------- |
| abc123   | AMOUNT_MISMATCH    | HIGH     | Sales   | -₹250.00   | 99%        | Sales=₹1,500 Finance=₹1,250. Possible partial payment recorded.     |
| def456   | MISSING_IN_FINANCE | HIGH     | Sales   | —          | 100%       | Order exists in Sales but not in Finance. Possible sync failure.    |
| ghi789   | DUPLICATE_CUSTOMER | MEDIUM   | CRM     | —          | 94%        | "Rahul Sharma" and "Rahul S." are likely the same customer.         |
| jkl012   | ANOMALY            | CRITICAL | Finance | —          | 97%        | Transaction ₹4,50,000 is a statistical outlier. Review immediately. |

---

## Key Design Decisions

**Real data over synthetic** — Olist has genuine reconciliation gaps between payment amounts and order item totals built into the dataset. Every flagged issue traces back to a real row in the source data, not an artificially injected error.

**MySQL views for Power BI** — The dashboard reads from pre-computed SQL views rather than raw tables or Excel exports. This means hitting Refresh in Power BI immediately reflects any new issues written by the pipeline without rebuilding anything.

**Single output table** — All four phases write to one `data_quality_issues` table. Phase 2 writes deterministic flags. Phase 3 appends AI-detected issues. Phase 4 reads everything. This keeps the architecture simple and the dashboard always current.

**Severity tiering** — Every issue is tagged CRITICAL / HIGH / MEDIUM / LOW based on financial impact thresholds. This lets business users prioritise which issues to investigate first rather than reviewing thousands of low-impact flags.

---

## .gitignore

```
config.py
.env
phase1_data/data/
phase1_data/exports/
phase3_ai/models/
__pycache__/
*.pyc
*.pkl
```

---
