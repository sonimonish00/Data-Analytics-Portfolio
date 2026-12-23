-- TableA : where we use python-panda instead of imp/exp of sql(pgAdmin4) to create this table from csv bcz sql was slow
-- Create TableB (Filtered & data leakage done) from TableA to export in python for data cleaning & training
DROP TABLE IF EXISTS "TableB";

CREATE TABLE "TableB" AS
SELECT
    loan_amnt,
    term,
    int_rate,
    annual_inc,
    dti,
    grade,
    purpose,
    emp_length,
    (
        fico_range_high + fico_range_low
    ) / 2 AS fico_avg,
    CASE
        WHEN loan_status = 'Fully Paid' THEN 0
        WHEN loan_status = 'Charged Off' THEN 1
    END AS loan_default
FROM "TableA"
WHERE
    loan_status IN ('Fully Paid', 'Charged Off');