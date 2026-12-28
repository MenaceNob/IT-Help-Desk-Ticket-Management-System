import sqlite3


def initialize_database():
    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            issue TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset_name TEXT NOT NULL,
            asset_type TEXT NOT NULL,
            serial_number TEXT UNIQUE NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database connected successfully!")




def create_ticket():
    print("\n========== CREATE SUPPORT TICKET ==========")

    name = input("Enter the user's name: ").strip()
    if not name:
        print("User's name cannot be empty.")
        return

    issue = input("Describe the IT problem: ").strip()
    if not issue:
        print("Issue description cannot be empty.")
        return

    print("\nSelect ticket priority:")
    print("1. Low")
    print("2. Medium")
    print("3. High")

    priority_choice = input("Choose priority (1-3): ")

    if priority_choice == "1":
        priority = "Low"
    elif priority_choice == "2":
        priority = "Medium"
    elif priority_choice == "3":
        priority = "High"
    else:
        print("\nInvalid priority. Ticket was not created.")
        return

    connection = sqlite3.connect("helpdesk.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tickets (name, issue, priority, status)
        VALUES (?, ?, ?, ?)
    """, (name, issue, priority, "Open"))

    ticket_id = cursor.lastrowid

    connection.commit()
    connection.close()

    print("\n========== TICKET CREATED ==========")
    print(f"Ticket ID: {ticket_id}")
    print(f"User: {name}")
    print(f"Issue: {issue}")
    print(f"Priority: {priority}")
    print("Status: Open")
    print("Ticket saved successfully!")



def view_all_tickets():
    print("\n========== ALL SUPPORT TICKETS ==========")

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tickets")
    saved_tickets = cursor.fetchall()

    connection.close()

    if not saved_tickets:
        print("No tickets have been created yet.")
        return

    for ticket in saved_tickets:
        print("\n-----------------------------------")
        print(f"Ticket ID: {ticket[0]}")
        print(f"User: {ticket[1]}")
        print(f"Issue: {ticket[2]}")
        print(f"Priority: {ticket[3]}")
        print(f"Status: {ticket[4]}")
        print("-----------------------------------")


def search_ticket():
    print("\n========== SEARCH FOR A TICKET ==========")

    ticket_id = input("Enter the ticket ID: ").strip()

    if not ticket_id.isdigit():
        print("Invalid ticket ID. Please enter a number.")
        return

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM tickets WHERE id = ?",
        (int(ticket_id),)
    )

    ticket = cursor.fetchone()

    connection.close()

    if ticket is None:
        print("\nTicket not found.")
        return

    print("\n========== TICKET FOUND ==========")
    print(f"Ticket ID: {ticket[0]}")
    print(f"User: {ticket[1]}")
    print(f"Issue: {ticket[2]}")
    print(f"Priority: {ticket[3]}")
    print(f"Status: {ticket[4]}")


def update_ticket():
    print("\n========== UPDATE SUPPORT TICKET ==========")

    ticket_id = input("Enter the ticket ID: ").strip()

    if not ticket_id.isdigit():
        print("Invalid ticket ID. Please enter a number.")
        return

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM tickets WHERE id = ?",
        (int(ticket_id),)
    )

    ticket = cursor.fetchone()

    if ticket is None:
        print("\nTicket not found.")
        connection.close()
        return

    print("\n========== CURRENT TICKET ==========")
    print(f"Ticket ID: {ticket[0]}")
    print(f"User: {ticket[1]}")
    print(f"Issue: {ticket[2]}")
    print(f"Priority: {ticket[3]}")
    print(f"Current Status: {ticket[4]}")

    if ticket[4] == "Closed":
        print("\nThis ticket is already closed and cannot be updated.")
        connection.close()
        return

    print("\nSelect the new status:")
    print("1. Open")
    print("2. In Progress")

    status_choice = input("Choose status (1-2): ")

    if status_choice == "1":
        new_status = "Open"
    elif status_choice == "2":
        new_status = "In Progress"
    else:
        print("\nInvalid status choice.")
        connection.close()
        return

    cursor.execute(
        "UPDATE tickets SET status = ? WHERE id = ?",
        (new_status, int(ticket_id))
    )

    connection.commit()
    connection.close()

    print("\nTicket updated successfully!")
    print(f"New Status: {new_status}")



def close_ticket():
    print("\n========== CLOSE SUPPORT TICKET ==========")

    ticket_id = input("Enter the ticket ID: ").strip()

    if not ticket_id.isdigit():
        print("Invalid ticket ID. Please enter a number.")
        return

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM tickets WHERE id = ?",
        (int(ticket_id),)
    )

    ticket = cursor.fetchone()

    if ticket is None:
        print("\nTicket not found.")
        connection.close()
        return

    print("\n========== TICKET DETAILS ==========")
    print(f"Ticket ID: {ticket[0]}")
    print(f"User: {ticket[1]}")
    print(f"Issue: {ticket[2]}")
    print(f"Priority: {ticket[3]}")
    print(f"Current Status: {ticket[4]}")

    if ticket[4] == "Closed":
        print("\nThis ticket is already closed.")
        connection.close()
        return

    confirmation = input(
        "\nAre you sure you want to close this ticket? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        cursor.execute(
            "UPDATE tickets SET status = ? WHERE id = ?",
            ("Closed", int(ticket_id))
        )

        connection.commit()

        print("\nTicket closed successfully!")

    else:
        print("\nTicket closure cancelled.")

    connection.close()







def register_asset():
    print("\n========== REGISTER NEW ASSET ==========")

    asset_name = input("Enter asset name: ").strip()

    if not asset_name:
        print("Asset name cannot be empty.")
        return

    print("\nSelect asset type:")
    print("1. Desktop Computer")
    print("2. Laptop")
    print("3. Printer")
    print("4. Monitor")
    print("5. Other")

    type_choice = input("Choose asset type (1-5): ")

    asset_types = {
        "1": "Desktop Computer",
        "2": "Laptop",
        "3": "Printer",
        "4": "Monitor",
        "5": "Other"
    }

    if type_choice not in asset_types:
        print("Invalid asset type.")
        return

    asset_type = asset_types[type_choice]

    serial_number = input("Enter serial number: ").strip()

    if not serial_number:
        print("Serial number cannot be empty.")
        return

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO assets
            (asset_name, asset_type, serial_number, status)
            VALUES (?, ?, ?, ?)
        """, (asset_name, asset_type, serial_number, "Available"))

        connection.commit()

        print("\n========== ASSET REGISTERED ==========")
        print(f"Asset ID: {cursor.lastrowid}")
        print(f"Asset Name: {asset_name}")
        print(f"Asset Type: {asset_type}")
        print(f"Serial Number: {serial_number}")
        print("Status: Available")

    except sqlite3.IntegrityError:
        print("\nThis serial number is already registered.")

    finally:
        connection.close()




def view_all_assets():
    print("\n========== ALL REGISTERED ASSETS ==========")

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM assets")
    assets = cursor.fetchall()

    connection.close()

    if not assets:
        print("\nNo assets have been registered yet.")
        return

    for asset in assets:
        print("\n-----------------------------------")
        print(f"Asset ID: {asset[0]}")
        print(f"Asset Name: {asset[1]}")
        print(f"Asset Type: {asset[2]}")
        print(f"Serial Number: {asset[3]}")
        print(f"Status: {asset[4]}")
        print("-----------------------------------")





def search_asset():
    print("\n========== SEARCH FOR AN ASSET ==========")

    asset_id = input("Enter the asset ID: ").strip()

    if not asset_id.isdigit():
        print("Invalid asset ID. Please enter a number.")
        return

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM assets WHERE id = ?",
        (int(asset_id),)
    )

    asset = cursor.fetchone()

    connection.close()

    if asset is None:
        print("\nAsset not found.")
        return

    print("\n========== ASSET FOUND ==========")
    print(f"Asset ID: {asset[0]}")
    print(f"Asset Name: {asset[1]}")
    print(f"Asset Type: {asset[2]}")
    print(f"Serial Number: {asset[3]}")
    print(f"Status: {asset[4]}")




def update_asset():
    print("\n========== UPDATE ASSET ==========")

    asset_id = input("Enter the asset ID: ").strip()

    if not asset_id.isdigit():
        print("Invalid asset ID. Please enter a number.")
        return

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM assets WHERE id = ?",
        (int(asset_id),)
    )

    asset = cursor.fetchone()

    if asset is None:
        print("\nAsset not found.")
        connection.close()
        return

    print("\n========== CURRENT ASSET ==========")
    print(f"Asset ID: {asset[0]}")
    print(f"Asset Name: {asset[1]}")
    print(f"Asset Type: {asset[2]}")
    print(f"Serial Number: {asset[3]}")
    print(f"Current Status: {asset[4]}")

    print("\nSelect the new status:")
    print("1. Available")
    print("2. In Use")
    print("3. Under Maintenance")

    status_choice = input("Choose status (1-3): ")

    statuses = {
        "1": "Available",
        "2": "In Use",
        "3": "Under Maintenance"
    }

    if status_choice not in statuses:
        print("\nInvalid status choice.")
        connection.close()
        return

    new_status = statuses[status_choice]

    cursor.execute(
        "UPDATE assets SET status = ? WHERE id = ?",
        (new_status, int(asset_id))
    )

    connection.commit()
    connection.close()

    print("\nAsset updated successfully!")
    print(f"New Status: {new_status}")





def generate_reports():
    print("\n========== HELP DESK REPORTS ==========")

    connection = sqlite3.connect("helpdesk.db")
    cursor = connection.cursor()

    # Count all support tickets
    cursor.execute("SELECT COUNT(*) FROM tickets")
    total_tickets = cursor.fetchone()[0]

    # Count tickets by status
    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status = ?",
        ("Open",)
    )
    open_tickets = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status = ?",
        ("In Progress",)
    )
    in_progress_tickets = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status = ?",
        ("Closed",)
    )
    closed_tickets = cursor.fetchone()[0]

    # Count all registered assets
    cursor.execute("SELECT COUNT(*) FROM assets")
    total_assets = cursor.fetchone()[0]

    # Count assets by status
    cursor.execute(
        "SELECT COUNT(*) FROM assets WHERE status = ?",
        ("Available",)
    )
    available_assets = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM assets WHERE status = ?",
        ("In Use",)
    )
    in_use_assets = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM assets WHERE status = ?",
        ("Under Maintenance",)
    )
    maintenance_assets = cursor.fetchone()[0]

    connection.close()

    print("\n--- SUPPORT TICKET SUMMARY ---")
    print(f"Total Tickets: {total_tickets}")
    print(f"Open Tickets: {open_tickets}")
    print(f"In Progress Tickets: {in_progress_tickets}")
    print(f"Closed Tickets: {closed_tickets}")

    print("\n--- ASSET SUMMARY ---")
    print(f"Total Assets: {total_assets}")
    print(f"Available Assets: {available_assets}")
    print(f"Assets In Use: {in_use_assets}")
    print(f"Assets Under Maintenance: {maintenance_assets}")

    print("\n======================================")










def main():
    initialize_database()

    while True:
        print("\n===================================")
        print("       IT HELP DESK SYSTEM")
        print("===================================")
        print("1. Create Support Ticket")
        print("2. View All Tickets")
        print("3. Search for a Ticket")
        print("4. Update Ticket")
        print("5. Close Ticket")
        print("6. Register New Asset")
        print("7. View All Assets")
        print("8. Search for an Asset")
        print("9. Update Asset")
        print("10. Generate Help Desk Reports")
        print("11. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            create_ticket()
        elif choice == "2":
            view_all_tickets()
        elif choice == "3":
            search_ticket()
        elif choice == "4":
            update_ticket()
        elif choice == "5":
            close_ticket()
        elif choice == "6":
            register_asset()
        elif choice == "7":
            view_all_assets()
        elif choice == "8":
            search_asset()
        elif choice == "9":
            update_asset()
        elif choice == "10":
            generate_reports()

        elif choice == "11":
         print("\nThank you for using the IT Help Desk System!")
         break

    else:
     print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()


        



