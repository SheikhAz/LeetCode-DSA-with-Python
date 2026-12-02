-- Write your PostgreSQL query statement below
SELECT
e.employee_id ,
e.name ,
COUNT(c.reports_to) AS reports_count,
ROUND(AVG(c.age)) AS average_age
FROM Employees AS e
JOIN Employees AS c
    ON e.employee_id = c.reports_to
GROUP BY e.employee_id,e.name
ORDER BY e.employee_id;