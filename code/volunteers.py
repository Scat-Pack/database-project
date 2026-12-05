from database import execute_query, fetch_data, required_input

def add_volunteer():

    try:
        volunteer_id = required_input("Volunteer ID: ")
        first_name = required_input("First name: ")
        last_name = required_input("Last name: ")
        email = required_input("Email: ")
        phone = required_input("Phone number: ")

    except ValueError as e:
        print(e)
        return

    query = """
        DELETE FROM VOLUNTEER
        WHERE Volunteer_ID = ?
        AND NOT EXISTS (
            SELECT 1
            FROM RECORDS
            WHERE RECORDS.Volunteer_ID = VOLUNTEER.Volunteer_ID
        )
    """
    result = execute_query(query, (
        volunteer_id,
        first_name,
        last_name,
        email,
        phone
    ))    

    if result == 1:
        print("Volunteer added successfully.")

def view_volunteers():
    query = """
        SELECT *
        FROM VOLUNTEER
        ORDER BY Last_Name, First_Name
    """

    fetch_data(query)

def search_volunteer():

    name = input("Enter volunteer name or ID: ").strip()

    query = """
        SELECT * 
        FROM VOLUNTEER
        WHERE First_Name LIKE ?
            OR Last_Name LIKE ?
            OR Volunteer_ID = ?
    """

    fetch_data(query, (
        f"%{name}%",
        f"%{name}%",
        name
    ))

def update_volunteers():
    try:
        volunteer_id = required_input("Volunteer ID: ")
        first_name = required_input("New first name: ")
        last_name = required_input("New last name: ")
        email = required_input("New email: ")
        phone = required_input("New phone number: ")

    except ValueError as e:
        print(e)
        return

    query = """
        UPDATE VOLUNTEER
        SET First_Name = ?,
            Last_Name = ?,
            Email = ?,
            Phone = ?
        WHERE Volunteer_ID = ?
    """

    result = execute_query(query, (
        first_name,
        last_name,
        email,
        phone,
        volunteer_id
    ))

    if result == 1:
        print("Volunteer updated successfully!")
    elif result == 0:
        print("Volunteer not found.")

def delete_volunteer():

    volunteer_id = input("Volunteer ID: ").strip()

    confirm = input("Confirm deletion (y/n): ")

    if confirm.lower() != "y":
        print("Deletion cancelled. ")
        return 

    query = """
        DELETE FROM VOLUNTEER
        WHERE Volunteer_ID = ?
        AND NOT EXISTS(
            SELECT 1
            FROM RECORDS
            WHERE RECORDS.Volunteer_ID = VOLUNTEER.Volunteer_ID
        )
    """

    result = execute_query(query, (volunteer_id,))

    if result == 1:
        print("Volunteer deleted successfully.")
    
    elif result == 0:
        print("Volunteer not found or has no service history.")

def count_volunteers():

    query = """
        SELECT COUNT(*) AS Total_Volunteers
        FROM VOLUNTEER
    """

    fetch_data(query)        
    
def volunteer_menu():
    while True:

        print("\n--- VOLUNTEER MANAGEMENT ---")
        print("1. Add Volunteer")
        print("2. View Volunteers")
        print("3. Search Volunteer")
        print("4. Update Volunteers")
        print("5. Delete Volunteer")
        print("6. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_volunteer()
        elif choice == "2":
            view_volunteers()
        elif choice == "3":
            search_volunteer()
        elif choice == "4":
            update_volunteer()
        elif choice == "5":
            delete_volunteer()
        elif choice == "6":
            break

        else:
            print("Invalid choice. ")

