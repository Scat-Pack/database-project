import sqlite3
import math
from database import connect_db


def add_record():

    try:
        vol_id = int(input("Volunteer ID: "))
        session_id = int(input("Session ID: "))
        hours = float(input("Hours served: "))

    except ValueError:
        print("Invalid numerical input.")
        return

    if hours < 0:
        print("Hours must be a valid nonnegative number.")
        return

    conn = connect_db()

    try:
        conn.execute("""
            INSERT INTO RECORDS
            (Vol_ID, Session_ID, Hours_Served)
            VALUES (?, ?, ?)
        """, (vol_id, session_id, hours))

        conn.commit()
        print("Participation recorded successfully!")

    except sqlite3.IntegrityError:
        conn.rollback()
        print("Invalid ID or duplicate participation.")

    except sqlite3.Error as e:
        conn.rollback()
        print("Database error:", e)

    finally:
        conn.close()


def view_records():

    conn = connect_db()

    try:
        cursor = conn.execute("""
            SELECT R.Participate_ID,
                   V.First_Name,
                   V.Last_Name,
                   A.Name,
                   S.Date,
                   R.Hours_Served
            FROM RECORDS AS R
            INNER JOIN VOLUNTEER AS V
                ON R.Volunteer_ID = V.Volunteer_ID
            INNER JOIN ACTIVITY_SESSION AS S
                ON R.Session_ID = S.Session_ID
            INNER JOIN SERVICE_ACTIVITY AS A
                ON S.Activity_ID = A.Activity_ID
            ORDER BY S.Date DESC
        """)

        for record in cursor.fetchall():
            print(record)

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        conn.close()


def update_hours():

    try:
        participation_id = int(
            input("Participation ID: ")
        )

        hours = float(input("New service hours: "))

    except ValueError:
        print("Invalid input.")
        return

    if not math.isfinite(hours) or hours < 0:
        print("Hours must be a valid nonnegative number.")
        return

    conn = connect_db()

    try:
        cursor = conn.execute("""
            UPDATE RECORDS
            SET Hours_Served = ?
            WHERE Participate_ID = ?
        """, (hours, participation_id))

        conn.commit()

        if cursor.rowcount > 0:
            print("Service hours updated successfully!")
        else:
            print("Participation record not found.")

    except sqlite3.Error as e:
        conn.rollback()
        print("Database error:", e)

    finally:
        conn.close()


def records_menu():

    while True:

        print("\n--- PARTICIPATION MANAGEMENT ---")
        print("1. Record Participation")
        print("2. View Participation Records")
        print("3. Update Service Hours")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_record()

        elif choice == "2":
            view_records()

        elif choice == "3":
            update_hours()

        elif choice == "4":
            break

        else:
            print("Invalid choice.")