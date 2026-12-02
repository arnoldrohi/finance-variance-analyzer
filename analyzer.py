```python
import csv
import sqlite3
from datetime import datetime

DB_NAME = "finance_audit.db"
VARIANCE_THRESHOLD_PCT = 10.0

SAMPLE_LEDGER = [
    ("2026-11", "Operations", 450000.00, 482500.00),
    ("2026-11", "Logistics & Fleet", 320000.00, 374400.00),
    ("2026-11", "IT & Infrastructure", 180000.00, 169200.00),
    ("2026-11", "Procurement", 600000.00, 678000.00),
    ("2026-11", "Administration", 250000.00, 251000.00),
]


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS budget_variances (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            period TEXT NOT NULL,
            department TEXT NOT NULL,
            budget_amount REAL NOT NULL,
            actual_amount REAL NOT NULL,
            variance_amount REAL NOT NULL,
            variance_pct REAL NOT NULL,
            status TEXT NOT NULL,
            recorded_at TEXT NOT NULL
        )
    """)
    conn.commit()


def evaluate_variances(records: list[tuple], threshold: float = VARIANCE_THRESHOLD_PCT) -> list[dict]:
    results = []
    for period, dept, budget, actual in records:
        var_amt = actual - budget
        var_pct = (var_amt / budget) * 100 if budget else 0.0

        if var_pct > threshold:
            status = "FLAG: OVERRUN"
        elif var_pct < -5.0:
            status = "UNDER BUDGET"
        else:
            status = "OK"

        results.append({
            "period": period,
            "department": dept,
            "budget": round(budget, 2),
            "actual": round(actual, 2),
            "variance_amt": round(var_amt, 2),
            "variance_pct": round(var_pct, 2),
            "status": status,
        })
    return results


def calculate_financial_ratios(
    current_assets: float,
    current_liabilities: float,
    total_debt: float,
    total_equity: float,
    operating_income: float,
    revenue: float,
) -> dict:
    return {
        "Current Ratio": round(current_assets / current_liabilities, 2),
        "Debt-to-Equity": round(total_debt / total_equity, 2),
        "Operating Margin (%)": round((operating_income / revenue) * 100, 2),
    }


def main() -> None:
    conn = sqlite3.connect(DB_NAME)
    init_db(conn)

    evaluated = evaluate_variances(SAMPLE_LEDGER)
    timestamp = datetime.utcnow().isoformat()

    print(f"{'DEPARTMENT':<22} {'BUDGET':>12} {'ACTUAL':>12} {'VAR (%)':>10}   {'STATUS'}")
    print("-" * 75)

    with open("variance_report.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["period", "department", "budget", "actual", "variance_amt", "variance_pct", "status"],
        )
        writer.writeheader()

        for row in evaluated:
            writer.writerow(row)
            conn.execute(
                """
                INSERT INTO budget_variances
                (period, department, budget_amount, actual_amount, variance_amount, variance_pct, status, recorded_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    row["period"],
                    row["department"],
                    row["budget"],
                    row["actual"],
                    row["variance_amt"],
                    row["variance_pct"],
                    row["status"],
                    timestamp,
                ),
            )
            print(
                f"{row['department']:<22} {row['budget']:>12,.2f} {row['actual']:>12,.2f} "
                f"{row['variance_pct']:>+9.2f}%   {row['status']}"
            )

    conn.commit()
    conn.close()

    ratios = calculate_financial_ratios(
        current_assets=1250000,
        current_liabilities=680000,
        total_debt=950000,
        total_equity=1400000,
        operating_income=420000,
        revenue=2100000,
    )
    print("\nSummary Financial Ratios:")
    for name, val in ratios.items():
        print(f" - {name}: {val}")


if __name__ == "__main__":
    main()
