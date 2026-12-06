import mysql.connector
from datetime import date

# 1. Connect to MySQL (Ensure password matches yours!)
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="272006",  
    database="organ_donation_system"
)
cursor = db.cursor()

# ---------------- FUNCTIONS ----------------

def add_donor():
    full_name = input("Enter donor name: ")
    age = int(input("Enter age: "))
    blood_group = input("Enter blood group: ")
    organ = input("Enter organ: ")
    phone = input("Enter phone number: ")
    location = input("Enter location: ")
    status = input("Enter status (Alive/Deceased): ")
    
    # Updated query to match your MySQL table columns
    query = "INSERT INTO donors (full_name, age, blood_group, organ_to_donate,phone_number, city,status) VALUES (%s, %s, %s, %s, %s, %s,%s)"
    
    # We'll use 'location' for 'city' and a placeholder for phone number for now
    values = (full_name, age, blood_group, organ,phone,location,status)
    
    cursor.execute(query, values)
    db.commit()
    print(" ✅ Donor added successfully!")
    
def add_hospital():
    name = input("Enter hospital name: ")
    location = input("Enter location: ")
    cursor.execute("INSERT INTO hospitals (name, location) VALUES (%s, %s)",(name, location))
    db.commit()
    print(" ✅ Hospital added!")

def add_recipient():
    name = input("Enter recipient name: ")
    age = int(input("Enter age: "))
    blood = input("Enter blood group: ")
    organ = input("Enter required organ: ")
    hospital_id = int(input("Enter hospital ID: "))
    query = "INSERT INTO recipients (name, age, blood_group, organ_needed, hospital_id) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (name, age, blood, organ, hospital_id))
    db.commit()
    print(" ✅ Recipient added!")

def match_organ():
    try:
        
        donor_id = int(input("Enter donor ID: "))
        recipient_id = int(input("Enter recipient ID: "))
    
    # Check Compatibility
        cursor.execute("SELECT blood_group, organ_to_donate FROM donors WHERE donor_id = %s AND LOWER(status) = 'deceased'", (donor_id,))
        donor = cursor.fetchone()
        cursor.execute("SELECT blood_group, organ_needed FROM recipients WHERE recipient_id = %s", (recipient_id,))
        recipient = cursor.fetchone()
        print(f"\n---- DEBUG INFO ---")
        print(f"Donar Data: {donor}")
        print(f"Recipient Data:{recipient}")
        print(f"----------\n")
        if donor is None:
            print(" donor not found or not decreased.")
            return
        if recipient is None:
            print(" Recipient not found.")
            return

        d_blood =  donor[0].strip().lower() 
        r_blood = recipient[0].strip().lower() 
        d_organ = donor[1].strip().lower()
        r_organ = recipient[1].strip().lower()
        if d_blood == r_blood and d_organ == r_organ:
            cursor.execute("INSERT INTO organ_matches (donor_id, recipient_id, organ, match_date) VALUES (%s, %s, %s, %s)", 
                        (donor_id, recipient_id, donor[1], date.today()))
            db.commit()
            print(" ✅ Organ matched successfully!")
        else:
            print(" ❌ No match: Check blood group, organ type, or donor status.")
    except ValueError:
        print("please enter numeric IDs.")

def view_matches():
    try:
        query = """
        SELECT d.full_name, r.name, o.organ, o.match_date 
        FROM organ_matches o 
        JOIN donors d ON o.donor_id = d.donor_id 
        JOIN recipients r ON o.recipient_id = r.recipient_id
        """
        cursor.execute(query)
        results = cursor.fetchall()
        
        if not results:
            print("\n ℹ️ No matches found yet.")
        else:
            print("\n--- Successful Organ Matches ---")
            for row in results:
                print(f"Donor: {row[0]} -> Recipient: {row[1]} | Organ: {row[2]} | Date: {row[3]}")
    except Exception as e:
        print(f" ❌ Error viewing matches: {e}")
def delete_donor():
    donor_id = int(input("Enter Donor ID to delete: "))
    cursor.excute("DELETE FROM donors WHERE donor_id = %s",(donor_id,))
    db.commit()
    print(f" Donor ID {donor_id} deleted.")
# ---------------- MAIN MENU ----------------
while True:
    print("\n===== ORGAN DONATION SYSTEM =====")
    print("1. Add Donor\n2. Add Hospital\n3. Add Recipient\n4. Match Organ\n5. View Matches\n6. Delete Donor\n7. Exit")
    choice = input("Enter choice: ")
    if choice == '1': add_donor()
    elif choice == '2': add_hospital()
    elif choice == '3': add_recipient()
    elif choice == '4': match_organ()
    elif choice == '5': view_matches()
    elif choice == '6': delete_donor()
    elif choice == '7':
        print("Exiting...")
        break
    else:
        print("Invalid choice")