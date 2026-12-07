"""Create the deterministic synthetic source data used by this project."""

from __future__ import annotations

import calendar
import random
from pathlib import Path

import pandas as pd


SEED = 9
MONTHS = pd.period_range("2026-01", "2026-06", freq="M")
CATEGORIES = [
    "Food",
    "Groceries",
    "Transport",
    "Shopping",
    "Education",
    "Entertainment",
    "Healthcare",
    "Bills",
    "Travel",
    "Other",
]
PAYMENT_METHODS = ["UPI", "Debit Card", "Credit Card", "Cash"]

DESCRIPTIONS = {
    "Food": ["Cafe lunch", "Restaurant dinner", "Campus canteen meal", "Coffee shop", "Dosa breakfast"],
    "Groceries": ["Weekly supermarket", "Vegetable market", "Milk and groceries", "Online grocery delivery"],
    "Transport": ["Metro card top-up", "City bus pass", "Cab ride", "Fuel station", "Auto rickshaw"],
    "Shopping": ["Online apparel order", "Household supplies", "Footwear purchase", "Electronics accessory"],
    "Education": ["Textbook purchase", "Online course fee", "Study materials", "Exam registration"],
    "Entertainment": ["Movie tickets", "Music subscription", "Streaming subscription", "Game purchase"],
    "Healthcare": ["Pharmacy medicine", "Clinic consultation", "Dental check-up", "Health supplies"],
    "Bills": ["Electricity bill", "Internet bill", "Mobile bill", "Water bill"],
    "Travel": ["Intercity train ticket", "Hotel booking", "Flight ticket", "Weekend bus trip"],
    "Other": ["Stationery purchase", "Neighbourhood contribution", "Gift purchase", "Tailoring service"],
}

AMOUNT_RANGES = {
    "Food": (150, 950),
    "Groceries": (350, 2_100),
    "Transport": (60, 1_200),
    "Shopping": (350, 5_000),
    "Education": (500, 7_500),
    "Entertainment": (120, 2_800),
    "Healthcare": (200, 4_500),
    "Bills": (250, 3_000),
    "Travel": (900, 12_000),
    "Other": (100, 1_800),
}

MONTHLY_BUDGETS = {
    "Food": 3_400,
    "Groceries": 5_000,
    "Transport": 4_500,
    "Shopping": 15_500,
    "Education": 6_000,
    "Entertainment": 4_200,
    "Healthcare": 4_500,
    "Bills": 7_300,
    "Travel": 17_000,
    "Other": 4_300,
}


def build_expenses() -> pd.DataFrame:
    """Return 240 plausible, reproducible transactions from Jan to Jun 2026."""
    rng = random.Random(SEED)
    rows: list[dict[str, object]] = []
    transaction_id = 1001
    category_counts = {
        "Food": 6,
        "Groceries": 5,
        "Transport": 7,
        "Shopping": 5,
        "Education": 2,
        "Entertainment": 3,
        "Healthcare": 2,
        "Bills": 4,
        "Travel": 2,
        "Other": 4,
    }
    blank_category_ids = {1011, 1047, 1083, 1125, 1160, 1199}
    refund_ids = {1018, 1055, 1092, 1128, 1170, 1209, 1222, 1238}

    for month in MONTHS:
        year = month.year
        month_number = month.month
        last_day = calendar.monthrange(year, month_number)[1]
        dates = [month.start_time.date(), month.end_time.date()]
        dates.extend(
            pd.Timestamp(year, month_number, rng.randint(2, last_day - 1)).date()
            for _ in range(38)
        )
        rng.shuffle(dates)

        monthly_categories = [
            category
            for category, count in category_counts.items()
            for _ in range(count)
        ]
        rng.shuffle(monthly_categories)

        for index, (category, transaction_date) in enumerate(zip(monthly_categories, dates)):
            description = rng.choice(DESCRIPTIONS[category])
            amount = round(rng.uniform(*AMOUNT_RANGES[category]), 2)
            transaction_type = "Refund" if transaction_id in refund_ids else "Expense"
            if transaction_type == "Refund":
                # A refund reverses part of a prior purchase. Keep the stored amount positive.
                amount = round(min(amount, max(25, amount * rng.uniform(0.25, 0.70))), 2)
            original_category = "" if transaction_id in blank_category_ids else category
            note = "Sample refund" if transaction_type == "Refund" else ""

            rows.append(
                {
                    "TransactionID": transaction_id,
                    "TransactionDate": transaction_date.isoformat(),
                    "Description": description,
                    "Amount": amount,
                    "Category": original_category,
                    "PaymentMethod": rng.choices(
                        PAYMENT_METHODS, weights=[55, 22, 15, 8], k=1
                    )[0],
                    "TransactionType": transaction_type,
                    "Notes": note,
                }
            )
            transaction_id += 1

    return pd.DataFrame(rows)


def build_budgets() -> pd.DataFrame:
    """Return one monthly budget for each of the ten expense categories."""
    rows = []
    budget_id = 1
    for month in MONTHS:
        for category in CATEGORIES:
            rows.append(
                {
                    "BudgetID": budget_id,
                    "Month": str(month),
                    "Category": category,
                    "BudgetAmount": float(MONTHLY_BUDGETS[category]),
                }
            )
            budget_id += 1
    return pd.DataFrame(rows)


def generate_files(project_root: Path | None = None) -> tuple[Path, Path]:
    root = project_root or Path(__file__).resolve().parents[1]
    raw_dir = root / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    expenses_path = raw_dir / "expenses.csv"
    budgets_path = raw_dir / "monthly_budgets.csv"
    build_expenses().to_csv(expenses_path, index=False)
    build_budgets().to_csv(budgets_path, index=False)
    return expenses_path, budgets_path


if __name__ == "__main__":
    for path in generate_files():
        print(f"Created {path}")
