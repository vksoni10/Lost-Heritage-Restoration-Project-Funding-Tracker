-- complex_queries.sql
-- Provide examples of complex queries for demo

-- 1) Nested Query: Sites with ongoing projects
SELECT Name
FROM Heritage_Site
WHERE Site_ID IN (
    SELECT Site_ID
    FROM Restoration_Project
    WHERE Status = 'Ongoing'
);

-- 2) GROUP BY: Total funding received per project
SELECT fa.Project_ID, rp.Title, SUM(fa.Amount) AS Total_Funding
FROM Funding_Allocation fa
JOIN Restoration_Project rp ON fa.Project_ID = rp.Project_ID
GROUP BY fa.Project_ID, rp.Title
ORDER BY Total_Funding DESC;

-- 3) JOIN + Aggregation: Contractors working on each project and payments
SELECT rp.Project_ID, rp.Title, c.Name AS Contractor_Name, SUM(a.Payment_Amount) AS Total_Paid
FROM Restoration_Project rp
JOIN Activity act ON rp.Project_ID = act.Project_ID
JOIN Assignment a ON a.Activity_ID = act.Activity_ID
JOIN Contractor c ON a.Contractor_ID = c.Contractor_ID
GROUP BY rp.Project_ID, rp.Title, c.Name
ORDER BY rp.Project_ID, Total_Paid DESC;

-- 4) HAVING: Projects with more than 1 activity
SELECT Project_ID, COUNT(*) AS Activity_Count
FROM Activity
GROUP BY Project_ID
HAVING COUNT(*) > 1;
