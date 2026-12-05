-- =========================================
-- VOLUNTEER SERVICE TRACKING SYSTEM
-- TEN SQL QUERIES
-- =========================================


-- QUERY 1
-- Display all volunteers alphabetically

SELECT *
FROM VOLUNTEER
ORDER BY Last_Name ASC, First_Name ASC;


-- QUERY 2
-- Search for a volunteer by name

SELECT *
FROM VOLUNTEER
WHERE First_Name LIKE '%Jordan%'
   OR Last_Name LIKE '%Jordan%';


-- QUERY 3
-- Display participation records exceeding 3 hours

SELECT *
FROM RECORDS
WHERE CAST(Hours_Served AS REAL) > 3
ORDER BY CAST(Hours_Served AS REAL) DESC;


-- QUERY 4
-- Calculate total service hours per volunteer

SELECT V.Volunteer_ID,
       V.First_Name,
       V.Last_Name,
       SUM(CAST(R.Hours_Served AS REAL)) AS Total_Hours
FROM VOLUNTEER AS V
INNER JOIN RECORDS AS R
    ON V.Volunteer_ID = R.Volunteer_ID
GROUP BY V.Volunteer_ID,
         V.First_Name,
         V.Last_Name
ORDER BY Total_Hours DESC;


-- QUERY 5
-- Display complete volunteer participation history

SELECT V.First_Name,
       V.Last_Name,
       A.Name AS Activity_Name,
       S.Date,
       S.Location,
       R.Hours_Served
FROM VOLUNTEER AS V
INNER JOIN RECORDS AS R
    ON V.Volunteer_ID = R.Volunteer_ID
INNER JOIN ACTIVITY_SESSION AS S
    ON R.Session_ID = S.Session_ID
INNER JOIN SERVICE_ACTIVITY AS A
    ON S.Activity_ID = A.Activity_ID
ORDER BY S.Date DESC;


-- QUERY 6
-- Display sessions within a specific date range

SELECT *
FROM ACTIVITY_SESSION
WHERE Date BETWEEN '2026-11-01' AND '2026-11-30'
ORDER BY Date ASC;


-- QUERY 7
-- Count total number of Volunteers
SELECT COUNT(*) AS Total_Volunteers
FROM VOLUNTEER;

-- QUERY 8 
-- Find the Volunteer with the highest service hours

SELECT V.*, R.Hours_Served AS Highest_Hours
FROM VOLUNTEER AS V
INNER JOIN RECORDS AS R
ON V.Volunteer_ID = R.Volunteer_ID
ORDER BY R.Hours_Served + 0 DESC
LIMIT 1


-- QUERY 9
-- Search for Activity by Location

SELECT Activity_ID, Name, Location
FROM SERVICE_ACTIVITY
WHERE Location LIKE '%Atlanta%';

-- QUERY 10
-- Calculate Average Service Hours 

SELECT AVG(Hours_Served) AS Average_Hours
FROM RECORDS;