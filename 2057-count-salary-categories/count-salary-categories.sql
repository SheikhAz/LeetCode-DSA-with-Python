SELECT 'Low Salary' AS category,
       COALESCE(SUM(CASE WHEN income < 20000 THEN 1 ELSE 0 END), 0) AS accounts_count
FROM Accounts

UNION ALL

SELECT 'Average Salary',
       COALESCE(SUM(CASE WHEN income BETWEEN 20000 AND 50000 THEN 1 ELSE 0 END), 0)
FROM Accounts

UNION ALL

SELECT 'High Salary',
       COALESCE(SUM(CASE WHEN income > 50000 THEN 1 ELSE 0 END), 0)
FROM Accounts;