import sqlite3
from datetime import datetime
from database import execute_query, fetch_data, required_input


def get_session_details():

    activity_id = required_input("Activity ID: ")

    session_date = required_input("Date (YYYY-MM-DD): ")

    session_date = datetime.strptime(
        session_date, "%Y-%m-%d"
    ).strftime("%Y-%m-%d")

    location = required_input("Location: ")

    start_time = required_input("Start time (HH:MM): ")
    end_time = required_input("End time (HH:MM): ")

    start = datetime.strptime(start_time, "%H:%M")
    end = datetime.strptime(end_time, "%H:%M")

    if end <= start:
        raise ValueError(
            "End time must be after start time."
        )

    total_hours = (end - start).total_seconds() / 3600

    return (
        activity_id,
        session_date,
        location,
        start.strftime("%H:%M"),
        end.strftime("%H:%M"),
        round(total_hours, 2)
    )


def add_session():

    try:
        session_id = required_input("Session ID: ")
        details = get_session_details()

    except ValueError as e:
        print("Invalid input:", e)
        return

    query = """
        INSERT INTO ACTIVITY_SESSION
        (Session_ID, Activity_ID, Date, Location,
         Start_Time, End_Time, Total_Hours)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    result = execute_query(query, (
        session_id,
        *details
    ))

    if result == 1:
        print("Session added successfully!")
        print("Total hours:", details[-1])


def view_sessions():

    query = """
        SELECT S.Session_ID,
               A.Name AS Activity_Name,
               S.Date,
               S.Location,
               S.Start_Time,
               S.End_Time,
               S.Total_Hours
        FROM ACTIVITY_SESSION AS S
        INNER JOIN SERVICE_ACTIVITY AS A
            ON S.Activity_ID = A.Activity_ID
        ORDER BY S.Date
    """

    fetch_data(query)


def search_session():

    session_id = input("Enter Session ID: ").strip()

    query = """
        SELECT *
        FROM ACTIVITY_SESSION
        WHERE Session_ID = ?
    """

    fetch_data(query, (session_id,))


def update_session():

    try:
        session_id = required_input("Session ID: ")
        details = get_session_details()

    except ValueError as e:
        print("Invalid input:", e)
        return

    query = """
        UPDATE ACTIVITY_SESSION
        SET Activity_ID = ?,
            Date = ?,
            Location = ?,
            Start_Time = ?,
            End_Time = ?,
            Total_Hours = ?
        WHERE Session_ID = ?
    """

    result = execute_query(query, (
        *details,
        session_id
    ))

    if result == 1:
        print("Session updated successfully!")

    elif result == 0:
        print("Session not found.")


def delete_session():

    session_id = input("Session ID: ").strip()

    confirm = input("Confirm deletion (y/n): ")

    if confirm.lower() != "y":
        print("Deletion cancelled.")
        return

    query = """
        DELETE FROM ACTIVITY_SESSION
        WHERE Session_ID = ?
        AND NOT EXISTS (
            SELECT 1
            FROM RECORDS
            WHERE RECORDS.Session_ID =
                  ACTIVITY_SESSION.Session_ID
        )
    """

    result = execute_query(query, (session_id,))

    if result == 1:
        print("Session deleted successfully!")

    elif result == 0:
        print("Session not found or has participation records.")


def session_menu():

    while True:

        print("\n--- ACTIVITY SESSION MANAGEMENT ---")
        print("1. Add Session")
        print("2. View Sessions")
        print("3. Search Session")
        print("4. Update Session")
        print("5. Delete Session")
        print("6. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_session()

        elif choice == "2":
            view_sessions()

        elif choice == "3":
            search_session()

        elif choice == "4":
            update_session()

        elif choice == "5":
            delete_session()

        elif choice == "6":
            break

        else:
            print("Invalid choice.")