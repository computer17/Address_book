import mysql.connector
import webbrowser
DB_NAME = "addressbook"
TABLE_NAME = "contacts"

conn = mysql.connector.connect(
    host='localhost',
    user='root',       
    password='purab'    
)
cursor = conn.cursor()

cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
print(f" Database '{DB_NAME}' ensured.")

conn.database = DB_NAME

cursor.execute(f"""
CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
    contact_id INT PRIMARY KEY,
    name VARCHAR(100),
    address VARCHAR(255),
    email VARCHAR(100),
    postal_code VARCHAR(20),
    special_note TEXT
)
""")
print(f" Table '{TABLE_NAME}' ensured.")

def add_contact():
    try:
        contact_id = int(input("Enter contact ID: "))
        name = input("Enter name: ")
        address = input("Enter address: ")
        email = input("Enter email: ")
        postal_code = input("Enter postal code: ")
        special_note = input("Enter special note: ")

        query = f"""
        INSERT INTO {TABLE_NAME} (contact_id, name, address, email, postal_code, special_note)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        values = (contact_id, name, address, email, postal_code, special_note)

        cursor.execute(query, values)
        conn.commit()
        print("Contact added successfully.")
    except mysql.connector.Error as err:
        print(" Error:", err)

def show_contacts():
    cursor.execute(f"SELECT * FROM {TABLE_NAME}")
    records = cursor.fetchall()
    if records:
        for row in records:
            print(f"\nID: {row[0]}\nName: {row[1]}\nAddress: {row[2]}\nEmail: {row[3]}\nPostal Code: {row[4]}\nNote: {row[5]}")
    else:
        print(" No contacts found.")

def open_in_maps():
    try:
        contact_id = int(input("Enter contact ID to open address in Google Maps: "))
        cursor.execute(f"SELECT address FROM {TABLE_NAME} WHERE contact_id = %s", (contact_id,))
        result = cursor.fetchone()
        if result:
            address = result[0].replace(" ", "+")
            url = f"https://www.google.com/maps/search/?api=1&query={address}"
            print("Opening in browser...")
            webbrowser.open(url)
        else:
            print("Contact not found.")
    except Exception as e:
        print(" Error:", e)
def delete_contact():
    try:
        contact_id = int(input("Enter contact ID to delete: "))
        cursor.execute(f"SELECT * FROM {TABLE_NAME} WHERE contact_id = %s", (contact_id,))
        result = cursor.fetchone()
        if result:
            cursor.execute(f"DELETE FROM {TABLE_NAME} WHERE contact_id = %s", (contact_id,))
            conn.commit()
            print(f"Contact with ID {contact_id} deleted successfully.")
        else:
            print("❌ Contact not found.")
    except Exception as e:
        print("Error:", e)

while True:
    print("\n--- Address Book ---")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Open Address in Google Maps")
    print("4. Delete a Contact by ID")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        show_contacts()
    elif choice == '3':
        open_in_maps()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        print("Exiting program.")
        break
    else:
        print("Invalid option. Try again.")

# Cleanup
cursor.close()
conn.close()