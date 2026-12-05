import sqlite3
from database import connect_db, execute_query, fetch_data, required_input

def add_activity():

    name = input("Activity name: ").strip()
    description = input("Description: ").strip()
    location = input("Location: ").strip()

    if not name or not location:
        print("Name and location are required.")
        return

    conn = connect_db()

    try:
        conn.execute("""
            INSERT INTO SERVICE_ACTIVITY
            (Name, Description, Location)
            VALUES (?, ?, ?)
        """, (name, description, location))

        conn.commit()
        print("Activity added successfully!")

    except sqlite3.Error as e:
        conn.rollback()
        print("Database error:", e)

    finally:
        conn.close()


def view_activities():

    conn = connect_db()

    try:
        cursor = conn.execute("""
            SELECT *
            FROM SERVICE_ACTIVITY
            ORDER BY Name
        """)

        for activity in cursor.fetchall():
            print(activity)

    except sqlite3.Error as e:
        print("Database error:", e)

    finally:
        conn.close()

def search_activity():

    name = input("Enter activity name or ID: ").strip()

    query = """
        SELECT *
        FROM SERVICE_ACTIVITY
        WHERE Name LIKE ?
           OR Activity_ID = ?
    """

    fetch_data(query, (f"%{name}%", name))

def update_activity():

    try:
        activity_id = required_input("Activity ID: ")
        name = required_input("New activity name: ")
        description = required_input("New description: ")
        location = required_input("New location: ")

    except ValueError as e:
        print(e)
        return

    query = """
        UPDATE SERVICE_ACTIVITY
        SET Name = ?,
            Description = ?,
            Location = ?
        WHERE Activity_ID = ?
    """

    result = execute_query(query, (
        name,
        description,
        location,
        activity_id
    ))

    if result == 1:
        print("Activity updated successfully!")

    elif result == 0:
        print("Activity not found.")


def delete_activity():

    activity_id = input("Activity ID: ").strip()

    confirm = input("Confirm deletion (y/n): ")

    if confirm.lower() != "y":
        print("Deletion cancelled.")
        return

    query = """
        DELETE FROM SERVICE_ACTIVITY
        WHERE Activity_ID = ?
        AND NOT EXISTS (
            SELECT 1
            FROM ACTIVITY_SESSION
            WHERE ACTIVITY_SESSION.Activity_ID =
                  SERVICE_ACTIVITY.Activity_ID
        )
    """

    result = execute_query(query, (activity_id,))

    if result == 1:
        print("Activity deleted successfully!")

    elif result == 0:
        print("Activity not found or has existing sessions.")
def activity_menu():

    while True:

        print("\n--- SERVICE ACTIVITY MANAGEMENT ---")
        print("1. Add Activity")
        print("2. View Activities")
        print("3. Search Activities")
        print("4. Update Activities")
        print("5. Delete Activity")
        print("6. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            add_activity()

        elif choice == "2":
             view_activities()

        elif choice == "3":
            search_activity()

        elif choice == "4":
            update_activity()

        elif choice == "5":
            delete_activity()

        elif choice == "6":
            break

        else:
            print("Invalid choice.")