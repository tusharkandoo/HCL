# Reconciliation and validation report

## Python versus source CSV

| Measure | Source CSV | Python output | Result |
|---|---:|---:|---|
| Transaction rows | 240 | 240 | PASS |
| Gross expenses | ₹403,014.07 | ₹403,014.07 | PASS |
| Refunds | ₹6,778.18 | ₹6,778.18 | PASS |
| Net spending | ₹396,235.89 | ₹396,235.89 | PASS |
| Category net total | — | ₹396,235.89 | PASS |

Python reconciliation status: **PASS**.

## Required boundary and refund checks

- First or last day of month: 12 source transactions retained.
- Refund transactions: 8 rows reduce net spending by ₹6,778.18.
- Budget breaches in the generated sample: 21 category-month rows.
- Automated tests cover uncategorised transactions, refunds, month boundaries, empty input, duplicates, zero and missing budgets, invalid dates, negative amounts, exact-budget equality, and invalid transaction types.

## External-tool reconciliation

- Oracle FreeSQL accepted a read-only SELECT, but rejected CREATE TABLE with ORA-01031 (insufficient privileges). It then requested sign-in to save changes. No project tables, inserts, views, or procedure tests ran, and no Oracle data totals are claimed.
- Power BI Desktop was absent. The official Microsoft Store page was reachable, but the browser security review blocked opening the Store app. No installation or PBIX refresh is claimed.
- The SQL and Power BI scripts use the same cleaned transaction data and the same sign convention. Run the provided report queries after loading the data to complete those environment-specific checks.
