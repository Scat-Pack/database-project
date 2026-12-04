from volunteers import volunteer_menu
from activities import activity_menu
from sessions import session_menu
from records import records_menu
from reports import reports_menu
from database import connect_db


def main_menu():

    while True:

        print("\n======================================")
        print("  VOLUNTEER SERVICE TRACKING SYSTEM")
        print("======================================")

        print("1. Manage Volunteers")
        print("2. Manage Service Activities")
        print("3. Manage Activity Sessions")
        print("4. Manage Participation Records")
        print("5. Generate Reports")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            volunteer_menu()

        elif choice == "2":
            activity_menu()

        elif choice == "3":
            session_menu()

        elif choice == "4":
            records_menu()

        elif choice == "5":
            reports_menu()

        elif choice == "6":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":

    conn = None

    try:
        conn = connect_db()

        tables = conn.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
        """).fetchall()

        table_names = {row[0].upper() for row in tables}

        required_tables = {
            "VOLUNTEER",
            "SERVICE_ACTIVITY",
            "ACTIVITY_SESSION",
            "RECORDS"
        }

        if not required_tables.issubset(table_names):
            raise ValueError(
                "Database is missing required tables."
            )

        print("Database connected successfully!")

    except Exception as e:
        print("Unable to start application:", e)

    else:
        conn.close()
        conn = None
        main_menu()

    finally:
        if conn is not None:
            conn.close()