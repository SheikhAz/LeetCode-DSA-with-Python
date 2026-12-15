-- Write your PostgreSQL query statement below
WITH RankedEmployee AS (
    SELECT
        e.name AS Department ,
        e.salary AS Salary, 
        d.name AS Employee,
        DENSE_RANK() OVER(
            PARTITION BY e.departmentId
            ORDER BY e.salary DESC
        ) AS salary_rank
    FROM Employee AS e
    JOIN Department AS d
    ON e.departmentId = d.id
)
SELECT
Department ,
Employee ,
Salary
FROM RankedEmployee
WHERE salary_rank <= 3;