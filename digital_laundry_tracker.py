# Digital Laundry Tracker
# Basic Python Mini Project
# No SQL / no external database / no third-party libraries

from datetime import datetime, timedelta

DATA_FILE = "laundry_records.txt"


def load_records():
    """Read laundry records from the text-file database."""
    records = []
    try:
        file = open(DATA_FILE, "r")
        for line in file:
            line = line.strip()
            if line == "":
                continue

            parts = line.split("|")
            if len(parts) == 7:
                record = {
                    "id": parts[0],
                    "name": parts[1],
                    "room": parts[2],
                    "clothes": parts[3],
                    "quantity": parts[4],
                    "given_date": parts[5],
                    "return_date": parts[6]
                }
                records.append(record)
        file.close()
    except FileNotFoundError:
        # The file will be created automatically when the first record is saved.
        pass

    return records


def save_records(records):
    """Save all laundry records to the text-file database."""
    file = open(DATA_FILE, "w")

    for record in records:
        line = (
            record["id"] + "|" +
            record["name"] + "|" +
            record["room"] + "|" +
            record["clothes"] + "|" +
            record["quantity"] + "|" +
            record["given_date"] + "|" +
            record["return_date"] + "\n"
        )
        file.write(line)

    file.close()


def get_next_id(records):
    """Generate the next simple laundry ID."""
    if len(records) == 0:
        return "L001"

    highest = 0

    for record in records:
        number = int(record["id"][1:])
        if number > highest:
            highest = number

    return "L" + str(highest + 1).zfill(3)


def add_laundry(records):
    """Add a new laundry submission."""
    print("\n--- Give Laundry ---")

    name = input("Enter student name: ").strip()
    room = input("Enter room/hostel number: ").strip()
    clothes = input("Enter clothes/items (example: Shirt,Pants): ").strip()
    quantity = input("Enter quantity: ").strip()

    if name == "" or room == "" or clothes == "" or quantity == "":
        print("Invalid input. All fields are required.")
        return

    if not quantity.isdigit() or int(quantity) <= 0:
        print("Quantity must be a positive number.")
        return

    today = datetime.now().date()
    return_date = today + timedelta(days=3)

    record = {
        "id": get_next_id(records),
        "name": name,
        "room": room,
        "clothes": clothes,
        "quantity": quantity,
        "given_date": str(today),
        "return_date": str(return_date)
    }

    records.append(record)
    save_records(records)

    print("\nLaundry submitted successfully.")
    print("Digital Laundry ID :", record["id"])
    print("Given Date         :", record["given_date"])
    print("Expected Return    :", record["return_date"])
    print("Keep the Digital Laundry ID for tracking.")


def view_all(records):
    """Display all stored laundry records."""
    print("\n--- All Laundry Records ---")

    if len(records) == 0:
        print("No laundry records found.")
        return

    for record in records:
        print("----------------------------------------")
        print("Laundry ID       :", record["id"])
        print("Student Name     :", record["name"])
        print("Room/Hostel      :", record["room"])
        print("Items            :", record["clothes"])
        print("Quantity         :", record["quantity"])
        print("Given Date       :", record["given_date"])
        print("Expected Return  :", record["return_date"])


def search_laundry(records):
    """Find a laundry record using its digital ID."""
    print("\n--- Track Laundry ---")
    laundry_id = input("Enter Digital Laundry ID: ").strip().upper()

    for record in records:
        if record["id"] == laundry_id:
            print("\nLaundry Found")
            print("----------------------------------------")
            print("Laundry ID       :", record["id"])
            print("Student Name     :", record["name"])
            print("Room/Hostel      :", record["room"])
            print("Items            :", record["clothes"])
            print("Quantity         :", record["quantity"])
            print("Given Date       :", record["given_date"])
            print("Expected Return  :", record["return_date"])

            today = datetime.now().date()
            expected = datetime.strptime(record["return_date"], "%Y-%m-%d").date()

            if today >= expected:
                print("Status           : READY / DUE")
            else:
                days_left = (expected - today).days
                print("Status           :", str(days_left), "day(s) remaining")
            return

    print("No laundry record found for this ID.")


def delete_laundry(records):
    """Delete a record after laundry has been collected."""
    print("\n--- Remove Collected Laundry ---")
    laundry_id = input("Enter Digital Laundry ID: ").strip().upper()

    for i in range(len(records)):
        if records[i]["id"] == laundry_id:
            del records[i]
            save_records(records)
            print("Laundry record removed successfully.")
            return

    print("No laundry record found for this ID.")


def show_menu():
    """Display the main menu."""
    print("\n========================================")
    print("       DIGITAL LAUNDRY TRACKER")
    print("========================================")
    print("1. Give Laundry")
    print("2. Track Laundry")
    print("3. View All Records")
    print("4. Remove Collected Laundry")
    print("5. Exit")
    print("========================================")


def main():
    records = load_records()

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_laundry(records)
        elif choice == "2":
            search_laundry(records)
        elif choice == "3":
            view_all(records)
        elif choice == "4":
            delete_laundry(records)
        elif choice == "5":
            print("Thank you for using Digital Laundry Tracker.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


main()
