import customtkinter as ctk
import mysql.connector
import webbrowser
from tkinter import messagebox
from datetime import date

# --- 1. System Configuration ---
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

try:
    db = mysql.connector.connect(
        host="localhost", user="root", password="272006", database="organ_donation_system"
    )
    cursor = db.cursor()
except Exception as e:
    print(f"Database Connection Error: {e}")

# Pricing for Payment Gateway logic
ORGAN_PRICES = {"Heart": 50000, "Kidney": 25000, "Liver": 35000, "Eyes": 10000}

class OrganDonationApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Medical Admin Dashboard v6.0")
        self.geometry("1100x700")
        self.configure(fg_color="#FFFFFF")
        
        # Start with Login
        self.show_login_screen()

    def clear_screen(self):
        for widget in self.winfo_children():
            widget.destroy()

    # --- 2. Security Tier ---
    def show_login_screen(self):
        self.clear_screen()
        self.login_frame = ctk.CTkFrame(self, width=400, height=500, fg_color="#F8F9F9", corner_radius=15)
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(self.login_frame, text=" ⚕️ORGAN PORTAL", font=("Roboto", 24, "bold"), text_color="#2C3E50").pack(pady=40)
        
        self.user_ent = ctk.CTkEntry(self.login_frame, placeholder_text="Username", width=280, height=40)
        self.user_ent.pack(pady=10)
        
        self.pass_ent = ctk.CTkEntry(self.login_frame, placeholder_text="Password", show="*", width=280, height=40)
        self.pass_ent.pack(pady=10)

        ctk.CTkButton(self.login_frame, text="LOG IN", command=self.login_logic, width=200, height=40, font=("Arial", 14, "bold")).pack(pady=40)

    def login_logic(self):
        if self.user_ent.get() == "admin" and self.pass_ent.get() == "1234":
            self.setup_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

    # --- 3. Main Dashboard Tier ---
    def setup_dashboard(self):
        self.clear_screen()
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=240, corner_radius=0, fg_color="#F2F4F4")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        ctk.CTkLabel(self.sidebar, text="🏥 DASHBOARD", font=("Roboto", 20, "bold"), text_color="#34495E").pack(pady=30)
        
        nav_items = [
            ("Add New Donor", self.form_donor),
            ("Add New Recipient", self.form_recipient),
            ("View All Donors", self.view_donors),
            ("View All Recipients", self.view_recipients),
            ("Network Inventory", self.view_inventory),
            ("Match & Payment", self.form_match),
            ("Match History", self.view_history)
        ]

        for text, cmd in nav_items:
            color = "#E67E22" if "Payment" in text else "#3498DB"
            ctk.CTkButton(self.sidebar, text=text, command=cmd, fg_color=color, height=40).pack(pady=8, padx=20, fill="x")

        ctk.CTkButton(self.sidebar, text="LOGOUT", fg_color="#C0392B", command=self.show_login_screen).pack(side="bottom", pady=30)

        # Content Area
        self.content = ctk.CTkScrollableFrame(self, fg_color="#FFFFFF", corner_radius=0)
        self.content.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.show_welcome()

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_welcome(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Hospital Management System", font=("Arial", 28, "bold"), text_color="#2C3E50").pack(pady=100)
        ctk.CTkLabel(self.content, text="Database Status: Connected | Session: Administrator", text_color="#7F8C8D").pack()

    # --- 4. Functionality Modules ---

    def view_donors(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="📋 REGISTERED DONORS", font=("Arial", 20, "bold"), text_color="#2C3E50").pack(pady=20)
        cursor.execute("SELECT donor_id, full_name, blood_group, organ_to_donate, status FROM donors")
        for r in cursor.fetchall():
            info = f" ID: {r[0]}  |  Name: {r[1]}  |  Blood: {r[2]}  |  Organ: {r[3]}  |  Status: {r[4]} "
            ctk.CTkLabel(self.content, text=info, fg_color="#EBF5FB", text_color="black", corner_radius=8, height=40).pack(pady=4, fill="x", padx=20)

    def view_recipients(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="📋 PATIENT QUEUE", font=("Arial", 20, "bold"), text_color="#2C3E50").pack(pady=20)
        cursor.execute("SELECT recipient_id, name, blood_group, organ_needed, hospital_id FROM recipients")
        for r in cursor.fetchall():
            info = f" ID: {r[0]}  |  Name: {r[1]}  |  Blood: {r[2]}  |  Organ: {r[3]}  |  Hospital ID: {r[4]} "
            ctk.CTkLabel(self.content, text=info, fg_color="#F4F6F7", text_color="black", corner_radius=8, height=40).pack(pady=4, fill="x", padx=20)

    def form_donor(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Register New Donor", font=("Arial", 22, "bold"), text_color="black").pack(pady=20)
        fields = ["Full Name", "Age", "Blood Group", "Organ", "Hospital ID (e.g. 1, 2, 3)", "Status (Deceased/Alive)"]
        ents = []
        for f in fields:
            e = ctk.CTkEntry(self.content, placeholder_text=f, width=400, height=40); e.pack(pady=10); ents.append(e)
        
        def save():
            try:
                cursor.execute("INSERT INTO donors (full_name, age, blood_group, organ_to_donate, city, status) VALUES (%s,%s,%s,%s,%s,%s)", 
                               (ents[0].get(), ents[1].get(), ents[2].get(), ents[3].get(), ents[4].get(), ents[5].get()))
                db.commit()
                messagebox.showinfo("Done", "Donor Saved Successfully")
                self.view_donors()
            except Exception as e: messagebox.showerror("Error", str(e))
        ctk.CTkButton(self.content, text="SUBMIT RECORD", command=save, width=200, height=45).pack(pady=30)

    def form_recipient(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="Register New Recipient", font=("Arial", 22, "bold"), text_color="black").pack(pady=20)
        fields = ["Patient Name", "Blood Group Required", "Organ Required", "Hospital ID Link"]
        ents = []
        for f in fields:
            e = ctk.CTkEntry(self.content, placeholder_text=f, width=400, height=40); e.pack(pady=10); ents.append(e)
        
        def save():
            try:
                cursor.execute("INSERT INTO recipients (name, age, blood_group, organ_needed, hospital_id) VALUES (%s,30,%s,%s,%s)", 
                               (ents[0].get(), ents[1].get(), ents[2].get(), ents[3].get()))
                db.commit()
                messagebox.showinfo("Done", "Recipient Linked Successfully")
                self.view_recipients()
            except Exception as e: messagebox.showerror("Error", str(e))
        ctk.CTkButton(self.content, text="LINK PATIENT", command=save, width=200, height=45).pack(pady=30)

    def view_inventory(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="🏥 LIVE ORGAN NETWORK TRACKING", font=("Arial", 20, "bold"), text_color="#2C3E50").pack(pady=20)
        cursor.execute("SELECT h.name, d.full_name, d.organ_to_donate, h.website_link FROM donors d JOIN hospitals h ON d.city = h.hospital_id WHERE d.status = 'Deceased'")
        records = cursor.fetchall()

        if not records:
            ctk.CTkLabel(self.content, text="No deceased donors available in the network.", text_color="gray").pack(pady=20)
        
        for r in records:
            row = ctk.CTkFrame(self.content, fg_color="#EBF5FB", corner_radius=10)
            row.pack(pady=5, fill="x", padx=20)
            
            info = f"HOSPITAL: {r[0]} | DONOR: {r[1]} | ORGAN: {r[2]}"
            ctk.CTkLabel(row, text=info, text_color="black").pack(side="left", padx=15, pady=10)
            
            link_url = r[3]
            ctk.CTkButton(row, text="Visit Portal", width=100, height=28, fg_color="#3498DB", 
                          command=lambda u=link_url: webbrowser.open(u)).pack(side="right", padx=15)

    def form_match(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="💳 BILLING & MATCHING GATEWAY", font=("Arial", 22, "bold"), text_color="black").pack(pady=20)
        d_id = ctk.CTkEntry(self.content, placeholder_text="Enter Donor ID", width=350, height=40); d_id.pack(pady=10)
        r_id = ctk.CTkEntry(self.content, placeholder_text="Enter Recipient ID", width=350, height=40); r_id.pack(pady=10)
        
        def run():
            cursor.execute("SELECT organ_to_donate FROM donors WHERE donor_id = %s AND status = 'Deceased'", (d_id.get(),))
            res = cursor.fetchone()
            if res:
                organ = res[0].capitalize()
                fee = ORGAN_PRICES.get(organ, 15000)
                if messagebox.askyesno("Authorize Payment", f"Organ: {organ}\nProcessing Fee: ₹{fee}\nConfirm match and payment?"):
                    cursor.execute("INSERT INTO organ_matches (donor_id, recipient_id, organ, match_date) VALUES (%s,%s,%s,%s)", (d_id.get(), r_id.get(), organ, date.today()))
                    db.commit()
                    messagebox.showinfo("Success", "Transaction Secure. Record Generated.")
                    self.view_history()
            else: messagebox.showwarning("Mismatch", "Incompatible or Donor not found.")
        ctk.CTkButton(self.content, text="VERIFY & PROCESS", fg_color="#E67E22", text_color="white", command=run, height=45).pack(pady=30)

    def view_history(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="📜 SUCCESSFUL TRANSPLANT LOGS", font=("Arial", 20, "bold"), text_color="#2C3E50").pack(pady=20)
        cursor.execute("SELECT d.full_name, r.name, o.organ FROM organ_matches o JOIN donors d ON o.donor_id = d.donor_id JOIN recipients r ON o.recipient_id = r.recipient_id")
        for m in cursor.fetchall():
            info = f" SUCCESS: {m[0]} ➔ {m[1]} ({m[2]}) "
            ctk.CTkLabel(self.content, text=info, fg_color="#FAD7A0", text_color="black", corner_radius=8, height=40).pack(pady=4, fill="x", padx=20)

if __name__ == "__main__":
    app = OrganDonationApp()
    app.mainloop()