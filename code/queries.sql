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
-- Calculate total service hours per activity

SELECT A.Activity_ID,
       A.Name AS Activity_Name,
       SUM(CAST(R.Hours_Served AS REAL)) AS Total_Hours
FROM SERVICE_ACTIVITY AS A
INNER JOIN ACTIVITY_SESSION AS S
    ON A.Activity_ID = S.Activity_ID
INNER JOIN RECORDS AS R
    ON S.Session_ID = R.Session_ID
GROUP BY A.Activity_ID, A.Name
ORDER BY Total_Hours DESC;


-- QUERY 8
-- Find volunteers who have never participated

SELECT V.Volunteer_ID,
       V.First_Name,
       V.Last_Name,
       V.Email
FROM VOLUNTEER AS V
LEFT JOIN RECORDS AS R
    ON V.Volunteer_ID = R.Volunteer_ID
WHERE R.Participate_ID IS NULL;


-- QUERY 9
-- Count participating volunteers per activity

SELECT A.Activity_ID,
       A.Name AS Activity_Name,
       COUNT(DISTINCT R.Volunteer_ID) AS Total_Volunteers,
       COALESCE(
           SUM(CAST(R.Hours_Served AS REAL)), 0
       ) AS Total_Hours
FROM SERVICE_ACTIVITY AS A
LEFT JOIN ACTIVITY_SESSION AS S
    ON A.Activity_ID = S.Activity_ID
LEFT JOIN RECORDS AS R
    ON S.Session_ID = R.Session_ID
GROUP BY A.Activity_ID, A.Name
ORDER BY Total_Volunteers DESC;


-- QUERY 10
-- Calculate total service hours by month

SELECT strftime('%Y-%m', S.Date) AS Month,
       COUNT(R.Participate_ID) AS Total_Participations,
       SUM(CAST(R.Hours_Served AS REAL)) AS Total_Hours
FROM ACTIVITY_SESSION AS S
INNER JOIN RECORDS AS R
    ON S.Session_ID = R.Session_ID
GROUP BY strftime('%Y-%m', S.Date)
ORDER BY Month ASC;