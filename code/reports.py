import sqlite3
from database import fetch_data


def volunteer_hours_report():

    print("\n--- VOLUNTEER SERVICE HOURS ---")

    query = """
        SELECT V.Volunteer_ID,
               V.First_Name,
               V.Last_Name,
               COALESCE(
                   SUM(CAST(R.Hours_Served AS REAL)), 0
               ) AS Total_Hours
        FROM VOLUNTEER AS V
        LEFT JOIN RECORDS AS R
            ON V.Volunteer_ID = R.Volunteer_ID
        GROUP BY V.Volunteer_ID,
                 V.First_Name,
                 V.Last_Name
        ORDER BY Total_Hours DESC
    """

    fetch_data(query)


def activity_summary_report():

    print("\n--- SERVICE ACTIVITY SUMMARY ---")

    query = """
        SELECT A.Activity_ID,
               A.Name AS Activity_Name,
               COUNT(DISTINCT R.Volunteer_ID)
                   AS Total_Volunteers,
               COALESCE(
                   SUM(CAST(R.Hours_Served AS REAL)), 0
               ) AS Total_Hours
        FROM SERVICE_ACTIVITY AS A
        LEFT JOIN ACTIVITY_SESSION AS S
            ON A.Activity_ID = S.Activity_ID
        LEFT JOIN RECORDS AS R
            ON S.Session_ID = R.Session_ID
        GROUP BY A.Activity_ID, A.Name
        ORDER BY Total_Hours DESC
    """

    fetch_data(query)


def monthly_hours_report():

    print("\n--- MONTHLY SERVICE HOURS ---")

    query = """
        SELECT strftime('%Y-%m', S.Date) AS Month,
               COUNT(R.Participate_ID)
                   AS Total_Participations,
               SUM(CAST(R.Hours_Served AS REAL))
                   AS Total_Hours
        FROM ACTIVITY_SESSION AS S
        INNER JOIN RECORDS AS R
            ON S.Session_ID = R.Session_ID
        GROUP BY strftime('%Y-%m', S.Date)
        ORDER BY Month
    """

    fetch_data(query)


def inactive_volunteers_report():

    print("\n--- INACTIVE VOLUNTEERS ---")

    query = """
        SELECT V.Volunteer_ID,
               V.First_Name,
               V.Last_Name,
               V.Email
        FROM VOLUNTEER AS V
        LEFT JOIN RECORDS AS R
            ON V.Volunteer_ID = R.Volunteer_ID
        WHERE R.Participate_ID IS NULL
    """

    fetch_data(query)

def highest_service_hours():

    query = """
        SELECT MAX(Hours_Served + 0) AS Highest_Hours
        FROM RECORDS
    """

    fetch_data(query)

def average_service_hours():

    query = """
        SELECT AVG(Hours_Served) AS Average_Hours
        FROM RECORDS
    """

    fetch_data(query)

def reports_menu():

    while True:

        print("\n--- GENERATE REPORTS ---")
        print("1. Volunteer Service Hours")
        print("2. Service Activity Summary")
        print("3. Monthly Service Hours")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            volunteer_hours_report()

        elif choice == "2":
            activity_summary_report()

        elif choice == "3":
            monthly_hours_report()

        elif choice == "4":
            break
        else:
            print("Invalid choice.")