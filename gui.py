import customtkinter as ctk
import mysql.connector
from tkinter import messagebox
from datetime import date

# --- 1. Database Connection ---
try:
    db = mysql.connector.connect(
        host="localhost", 
        user="root", 
        password="272006", 
        database="organ_donation_system"
    )
    cursor = db.cursor()
    print("✅ Connected to Hospital Database")
except Exception as e:
    print(f"❌ Connection Error: {e}")

# Organ Pricing Template for the Payment Gateway
ORGAN_PRICES = {"Heart": 50000, "Kidney": 25000, "Liver": 35000, "Eyes": 10000}

# --- 2. Database & Logic Functions ---

def save_donor(name, age, blood, organ, status, win):
    try:
        query = "INSERT INTO donors (full_name, age, blood_group, organ_to_donate, city, status) VALUES (%s, %s, %s, %s, %s, %s)"
        # Note: We use '1' as a placeholder for Hospital ID in the city column for your Join query
        cursor.execute(query, (name, int(age), blood, organ, "1", status))
        db.commit()
        messagebox.showinfo("Success", "✅ Donor Registered")
        win.destroy()
    except Exception as e:
        messagebox.showerror("Error", f"Save Failed: {e}")

def save_recipient(name, age, blood, organ, h_id, win):
    try:
        query = "INSERT INTO recipients (name, age, blood_group, organ_needed, hospital_id) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (name, int(age), blood, organ, int(h_id)))
        db.commit()
        messagebox.showinfo("Success", "✅ Recipient Added")
        win.destroy()
    except Exception as e:
        messagebox.showerror("Error", f"Save Failed: {e}")

def process_payment(d_id, r_id):
    try:
        cursor.execute("SELECT organ_to_donate, blood_group FROM donors WHERE donor_id = %s AND status = 'Deceased'", (d_id,))
        donor = cursor.fetchone()
        cursor.execute("SELECT organ_needed, blood_group FROM recipients WHERE recipient_id = %s", (r_id,))
        recipient = cursor.fetchone()

        if donor and recipient and donor[0].lower() == recipient[0].lower() and donor[1].upper() == recipient[1].upper():
            organ = donor[0].capitalize()
            fee = ORGAN_PRICES.get(organ, 15000)
            
            if messagebox.askyesno("Payment Gateway", f"Organ: {organ}\nProcessing Fee: ₹{fee}\nConfirm Payment?"):
                cursor.execute("INSERT INTO organ_matches (donor_id, recipient_id, organ, match_date) VALUES (%s, %s, %s, %s)", 
                               (d_id, r_id, organ, date.today()))
                db.commit()
                messagebox.showinfo("Success", "✅ Transaction Secure. Match Recorded.")
        else:
            messagebox.showwarning("Mismatch", "❌ Incompatible: Check Blood Group, Organ, or Donor Status.")
    except Exception as e:
        messagebox.showerror("Error", f"Logic Error: {e}")

# --- 3. GUI Windows ---

def open_add_donor():
    win = ctk.CTkToplevel(app); win.title("Add Donor"); win.geometry("300x450"); win.attributes("-topmost", True)
    ctk.CTkLabel(win, text="Full Name:").pack(); n = ctk.CTkEntry(win); n.pack()
    ctk.CTkLabel(win, text="Age:").pack(); a = ctk.CTkEntry(win); a.pack()
    ctk.CTkLabel(win, text="Blood Group:").pack(); b = ctk.CTkEntry(win); b.pack()
    ctk.CTkLabel(win, text="Organ:").pack(); o = ctk.CTkEntry(win); o.pack()
    ctk.CTkLabel(win, text="Status (Deceased/Alive):").pack(); s = ctk.CTkEntry(win); s.pack()
    ctk.CTkButton(win, text="Register", command=lambda: save_donor(n.get(), a.get(), b.get(), o.get(), s.get(), win)).pack(pady=20)

def open_add_recipient():
    win = ctk.CTkToplevel(app); win.title("Add Recipient"); win.geometry("300x400"); win.attributes("-topmost", True)
    ctk.CTkLabel(win, text="Name:").pack(); n = ctk.CTkEntry(win); n.pack()
    ctk.CTkLabel(win, text="Blood Group:").pack(); b = ctk.CTkEntry(win); b.pack()
    ctk.CTkLabel(win, text="Organ Needed:").pack(); o = ctk.CTkEntry(win); o.pack()
    ctk.CTkLabel(win, text="Hospital ID:").pack(); h = ctk.CTkEntry(win); h.pack()
    ctk.CTkButton(win, text="Add", command=lambda: save_recipient(n.get(), 25, b.get(), o.get(), h.get(), win)).pack(pady=20)

def open_match_payment_window():
    win = ctk.CTkToplevel(app); win.title("Billing & Matching"); win.geometry("300x300"); win.attributes("-topmost", True)
    ctk.CTkLabel(win, text="Donor ID:").pack(); d_id = ctk.CTkEntry(win); d_id.pack()
    ctk.CTkLabel(win, text="Recipient ID:").pack(); r_id = ctk.CTkEntry(win); r_id.pack()
    ctk.CTkButton(win, text="Verify & Pay", fg_color="orange", text_color="black", 
                  command=lambda: process_payment(d_id.get(), r_id.get())).pack(pady=20)

def view_hospital_network():
    net_win = ctk.CTkToplevel(app); net_win.title("Network Inventory"); net_win.geometry("500x400"); net_win.attributes("-topmost", True)
    ctk.CTkLabel(net_win, text="🏥 LIVE NETWORK INVENTORY", font=("Arial", 18, "bold")).pack(pady=10)
    cursor.execute("SELECT h.name, d.full_name, d.organ_to_donate FROM donors d JOIN hospitals h ON d.city = h.hospital_id WHERE d.status = 'Deceased'")
    for r in cursor.fetchall():
        ctk.CTkLabel(net_win, text=f"HOSPITAL: {r[0]} | DONOR: {r[1]} | ORGAN: {r[2]}").pack()

def view_matches():
    win = ctk.CTkToplevel(app); win.title("Success Records"); win.geometry("450x300"); win.attributes("-topmost", True)
    cursor.execute("SELECT d.full_name, r.name, o.organ FROM organ_matches o JOIN donors d ON o.donor_id = d.donor_id JOIN recipients r ON o.recipient_id = r.recipient_id")
    for m in cursor.fetchall():
        ctk.CTkLabel(win, text=f"SUCCESS: {m[0]} ➔ {m[1]} ({m[2]})").pack()

# --- 4. Main Dashboard ---
app = ctk.CTk()
app.geometry("500x650")
app.title("Hospital Admin Portal v3.0")

header = ctk.CTkFrame(app, corner_radius=0, fg_color="#1F6AA5")
header.pack(fill="x")
ctk.CTkLabel(header, text="🌐 ORGAN DONATION PORTAL", font=("Roboto", 24, "bold"), text_color="white").pack(pady=20)

ctk.CTkButton(app, text="Add New Donor", height=45, width=320, command=open_add_donor).pack(pady=10)
ctk.CTkButton(app, text="Add New Recipient", height=45, width=320, command=open_add_recipient).pack(pady=10)
ctk.CTkButton(app, text="📡 View Network Inventory", height=45, width=320, fg_color="#2E86C1", command=view_hospital_network).pack(pady=10)
ctk.CTkButton(app, text="💳 Run Matching & Payment", height=45, width=320, fg_color="#E67E22", text_color="black", command=open_match_payment_window).pack(pady=10)
ctk.CTkButton(app, text="View Successful Matches", height=45, width=320, fg_color="#9B59B6", command=view_matches).pack(pady=10)

ctk.CTkButton(app, text="Logout Session", fg_color="#E74C3C", command=app.quit).pack(pady=40)

app.mainloop()