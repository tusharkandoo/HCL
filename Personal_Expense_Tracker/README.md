# Personal Expense Tracker and Budget Dashboard

Academic Project 9 | Banking and Finance

## Project overview

This project cleans a deterministic synthetic expense CSV, assigns missing categories with documented keyword rules, calculates monthly and category spending, compares spending with budgets, and prepares the same data for Oracle SQL and Power BI.

The sample contains 240 transactions from January through June 2026 and 60 monthly category budgets. It is synthetic and does not represent real spending behaviour.

## Objectives and features

- Validate transaction dates, amounts, IDs, types, and required fields.
- Classify blank categories with transparent description rules.
- Treat refunds as positive stored amounts that reduce net spending.
- Produce monthly, category, payment method, and budget comparison outputs.
- Export four analysis charts, a data-quality report, and genuine sample-data insights.
- Generate Oracle insert statements from the processed data.
- Supply Oracle DDL, analysis queries, views, a budget procedure, and procedure test cases.
- Build the interactive Power BI Desktop report from the processed transaction and budget data.

Power BI Desktop was later used to build, save, and reopen the genuine three-page report. Oracle execution still requires an authenticated schema with CREATE TABLE privileges; no database execution is claimed.

## Technology

- Python 3.14, pandas, matplotlib, pytest
- Oracle SQL and PL/SQL scripts
- Power BI model files and DAX definitions
- Git

## Folder structure

    data/raw/              Deterministic source expenses and budgets
    data/processed/        Clean records, summaries, model dimensions, and Power BI inputs
    python/                Data generation, cleaning, analysis, and Oracle export scripts
    sql/                   Oracle DDL, inserts, reporting SQL, views, and PL/SQL tests
    powerbi/               Genuine PBIX report, DAX, theme, and dashboard documentation
    reports/               Data quality, findings, reconciliation, and charts
    documentation/         Problem, data model, architecture, user guide, and viva notes
    presentation/          College presentation and demo materials
    tests/                 Automated validation cases
    submission/            Supporting workbook, project report, and submission guide

## Dataset details

The generated CSV includes TransactionID, TransactionDate, Description, Amount, Category, PaymentMethod, TransactionType, and Notes. Amount values are positive magnitudes. TransactionType determines whether an amount adds to expenses or reduces them as a refund.

Six source rows have blank categories. The cleaning script resolves them with category-specific keywords. Unknown descriptions fall back to Other. Invalid dates, non-numeric or non-positive amounts, duplicate IDs after the first occurrence, invalid transaction types, and rows missing required fields are excluded and counted in the quality report.

## Requirements and setup

Use Python 3.10 or later. On Windows, from this project folder run:

    py -m venv .venv
    .venv\Scripts\activate
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt

Git is optional for running the analysis. Power BI Desktop is required to open or refresh the delivered PBIX. Oracle database access with schema privileges is required to execute the Oracle scripts.

## Run the Python project

Create the deterministic inputs:

    python python/generate_sample_data.py

Run cleaning, analysis, reports, charts, and the Oracle insert export:

    python python/main.py

Outputs appear in data/processed, reports, reports/charts, and sql/02_insert_data.sql. Rerunning the generator recreates the same sample. Run the main script again after changing either source CSV.

## Run the tests

    python -m pytest -q

The test suite covers uncategorised data, refunds, month boundaries, empty data, duplicate IDs, zero and missing budgets, invalid dates, negative amounts, exact budget equality, and invalid transaction types.

Latest verification in the project environment: **11 tests passed**. See reports/test_results.md.

## Run Oracle scripts

Open a new Oracle schema in Oracle SQL Developer, SQL*Plus, or Oracle Live SQL and run the scripts in this order:

1. sql/01_create_tables.sql
2. Run python/main.py to regenerate sql/02_insert_data.sql, then execute sql/02_insert_data.sql
3. sql/03_analysis_queries.sql
4. sql/04_create_views.sql
5. sql/05_budget_check_procedure.sql
6. sql/06_test_budget_check.sql

The insert script is generated from the cleaned rows and budget CSV. Run the table script only once in a fresh schema. The procedure test uses temporary rows in a future month and rolls them back. Oracle FreeSQL accepted a read-only SELECT, but the anonymous schema rejected CREATE TABLE with ORA-01031 and requested sign-in. No project tables or PL/SQL were executed, and no Oracle data totals are claimed.

## Open the Power BI dashboard

The genuine Power BI Desktop report is saved as `powerbi/Personal_Expense_Dashboard.pbix`. It contains Financial Overview, Category Analysis, and Budget Monitoring pages, with Month, Category, and Payment Method slicers. The report was reopened successfully; the Month slicer was exercised and its selected and cleared totals were checked. See `powerbi/dashboard_documentation.md` for the model and measure details.

## KPIs

- Gross Expenses: sum of amounts where TransactionType is Expense.
- Total Refunds: sum of positive stored amounts where TransactionType is Refund.
- Net Spending: Gross Expenses minus Total Refunds.
- Budget Remaining: Budget Amount minus Net Spending.
- Budget Utilisation: Net Spending divided by Budget Amount. It is undefined when the budget is zero.
- Budget Breach: Net Spending strictly greater than Budget Amount. Equality is within budget.

See reports/kpi_definitions.md for full definitions and edge cases.

## Findings

Findings are calculated from the generated sample and written to reports/analysis_insights.md. Do not present them as real-world consumer patterns.

## Verification and limitations

reports/validation_report.md records the CSV-to-Python reconciliation and final Power BI verification. The Power BI report displays the reconciled full-data totals. Oracle execution remains unverified because CREATE TABLE was denied in the available Oracle schema. The same sign convention, category labels, month keys, and input transactions are used in the prepared outputs.

The sample is small, synthetic, and covers six months. Rule-based categorisation can misclassify new descriptions. The delivered PBIX uses imported CSV data and must be refreshed in Power BI Desktop after source data changes.

## Submission package

The final project report PDF, supporting Excel workbook, and concise handoff guide are in `submission/`. The report embeds genuine screenshots captured from the Power BI Desktop report. See `submission/SUBMISSION_GUIDE.md` for the deliverables and verified status.

## Presentation

The 10-slide presentation, silent 50-second walkthrough video and suggested narration are in presentation/. The deck and video use generated sample-data findings and do not contain a fabricated Power BI screenshot. The video is a slide walkthrough, not a recording of Power BI Desktop.
