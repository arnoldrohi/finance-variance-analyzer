# Automated Financial Variance & Ratio Analyzer

A lightweight Python and SQLite toolkit designed to automate departmental budget-vs-actual variance checks, flag threshold anomalies, and compute core liquidity and efficiency ratios from raw ledger exports.

### 🎯 Key Capabilities
- **Automated Variance Detection:** Compares budgeted vs. actual departmental expenditure, calculating absolute and percentage variances and automatically flagging overruns exceeding a configurable threshold (default: `>10%`).
- **Financial Ratio Engine:** Computes Current Ratio, Debt-to-Equity, Operating Margin, and Return on Assets (ROA) directly from structured balance sheet and income statement inputs.
- **SQLite Audit Trail:** Stores historical monthly snapshots in a normalized SQLite database (`finance_audit.db`) for reproducible multi-period reporting.

### 🛠️ Tech Stack
- **Language:** Python 3 (Standard Library: `csv`, `sqlite3`, `statistics`, `datetime`)
- **Output:** Console audit summary + clean CSV variance report (`variance_report.csv`)

### 🚀 Quick Start
```bash
git clone [https://github.com/arnoldrohi/finance-variance-analyzer.git](https://github.com/arnoldrohi/finance-variance-analyzer.git)
cd finance-variance-analyzer
python3 analyzer.py
