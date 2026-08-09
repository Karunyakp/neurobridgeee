import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import csv
import uuid
import joblib
import numpy as np
from tkinter import messagebox  # Make sure this is imported
hospital_id = None  # This will store logged-in hospital’s ID
current_hospital_id = None  # This will hold the logged-in hospital's email or ID
import datetime
#recipient csv
import csv
#export csv of recipient 
def export_recipients_to_csv():
    import shutil
    try:
        shutil.copy("recipients.csv", "exported_recipients.csv")
        messagebox.showinfo("Export Successful", "Recipients exported to exported_recipients.csv")
    except Exception as e:
        messagebox.showerror("Error", f"Export failed: {e}")

#export donor details to csv
def export_donors_to_csv():
    try:
        with open("donors.csv", "r") as file:
            lines = file.readlines()

        with open("exported_donors.csv", "w", newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Name", "Age", "Blood Group", "Organ", "City", "State", "PIN", "Hospital ID"])  # Adjust headers as needed
            for line in lines:
                fields = line.strip().split(",")
                writer.writerow(fields)

        messagebox.showinfo("Export Success", "Donor data exported to 'exported_donors.csv'")
    except Exception as e:
        messagebox.showerror("Export Failed", str(e))

# --------------------- Setup ---------------------
window = tk.Tk()
window.title("Organ Donation Portal")
window.geometry("1100x700")
window.resizable(False, False)

# --------------------- Background & Logo ---------------------
try:
    bg_image = Image.open("background.png").resize((1100, 700))
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = tk.Label(window, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
except FileNotFoundError:
    window.configure(bg="#E0F2F1")

try:
    logo_image = Image.open("logo.png").resize((120, 120))
    logo_photo = ImageTk.PhotoImage(logo_image)
    logo_label = tk.Label(window, image=logo_photo, bg="white", bd=0)
    logo_label.image = logo_photo
    logo_label.place(x=20, y=20)
except FileNotFoundError:
    pass

# --------------------- Styling ---------------------
BTN_COLOR = "#00796B"
BTN_TEXT_COLOR = "#FFFFFF"
button_style = {
    "font": ("Arial", 14),
    "width": 25,
    "height": 2,
    "bg": BTN_COLOR,
    "fg": BTN_TEXT_COLOR,
    "activebackground": "#004D40",
    "activeforeground": "white",
    "cursor": "hand2",
    "bd": 0
}
#match organ 
def load_hospital_map():
    hospital_map = {}
    try:
        with open("hospitals.csv", "r") as hosp_file:
            for row in csv.reader(hosp_file):
                if len(row) >= 2:
                    hospital_map[row[1]] = row[0]  # email => name
    except FileNotFoundError:
        pass
    return hospital_map

# --------------------- Frame System ---------------------
frames = {}

def show_frame(name):
    for f in frames.values():
        f.place_forget()
    if name in frames:
        frames[name].place(relx=0.5, rely=0.5, anchor="center")

# --------------------- Navigation Frame ---------------------
frame_nav = tk.Frame(window, bg="white", bd=2, relief="ridge")
frames["nav"] = frame_nav

tk.Label(frame_nav, text="               WELCOME               ", font=("Helvetica", 18, "bold"), bg="white", fg="#006666", pady=20).pack()

tk.Button(frame_nav, text="Hospital Login", command=lambda: show_frame("login"), **button_style).pack(pady=10)
tk.Button(frame_nav, text="Admin Login", command=lambda: show_frame("admin_login"), **button_style).pack(pady=10)
# --------------------- Hospital Registration Frame ---------------------
frame_register = tk.Frame(window, bg="white")
frames["register"] = frame_register

tk.Label(frame_register, text="Hospital Registration", font=("Helvetica", 16, "bold"), bg="white", fg="#00695C").pack(pady=20)

tk.Label(frame_register, text="Hospital Name", bg="white").pack()
entry_hosp_name = tk.Entry(frame_register, font=("Arial", 12))
entry_hosp_name.pack(pady=5)

tk.Label(frame_register, text="Email", bg="white").pack()
entry_hosp_email = tk.Entry(frame_register, font=("Arial", 12))
entry_hosp_email.pack(pady=5)

tk.Label(frame_register, text="Password", bg="white").pack()
entry_hosp_password = tk.Entry(frame_register, show="*", font=("Arial", 12))
entry_hosp_password.pack(pady=5)
tk.Label(frame_register, text="Hospital phone number", bg="white").pack()
entry_hosp_phone = tk.Entry(frame_register, font=("Arial", 12))
entry_hosp_phone.pack(pady=5)
tk.Label(frame_register, text="PIN Code", bg="white").pack()
entry_hosp_pin = tk.Entry(frame_register, font=("Arial", 12))
entry_hosp_pin.pack(pady=5)

tk.Label(frame_register, text="City", bg="white").pack()
entry_hosp_city = tk.Entry(frame_register, font=("Arial", 12))
entry_hosp_city.pack(pady=5)

tk.Label(frame_register, text="State", bg="white").pack()
entry_hosp_state = tk.Entry(frame_register, font=("Arial", 12))
entry_hosp_state.pack(pady=5)

def register_hospital():
    name = entry_hosp_name.get().strip()
    email = entry_hosp_email.get().strip()
    password = entry_hosp_password.get().strip()
    phone =entry_hosp_phone.get().strip()
    pin = entry_hosp_pin.get().strip()
    
    city = entry_hosp_city.get().strip()
    state = entry_hosp_state.get().strip()

    if not all([name, email, password,phone, pin, city, state]):
        messagebox.showerror("Error", "Please fill all fields.")
        return

    with open("hospitals.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, email,phone, password, pin, city, state])

    messagebox.showinfo("Success", "Hospital Registered Successfully!")
    show_frame("nav")

tk.Button(frame_register, text="Register", command=register_hospital,
          font=("Arial", 12), bg="#4CAF50", fg="white", width=20).pack(pady=10)

tk.Button(frame_register, text="Back", command=lambda: show_frame("nav"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack()

# --------------------- Hospital Login Frame ---------------------
frame_login = tk.Frame(window, bg="white")
frames["login"] = frame_login

tk.Label(frame_login, text="Hospital Login", font=("Helvetica", 16, "bold"), bg="white").pack(pady=20)
tk.Label(frame_login, text="Email", bg="white").pack()
entry_login_email = tk.Entry(frame_login, font=("Arial", 12))
entry_login_email.pack(pady=5)
tk.Label(frame_login, text="Password", bg="white").pack()
entry_login_password = tk.Entry(frame_login, font=("Arial", 12), show="*")
entry_login_password.pack(pady=5)

def check_hospital_credentials(email, password):
    try:
        with open("hospitals.csv", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) >= 3 and parts[1] == email and parts[2] == password:
                    return True
    except FileNotFoundError:
        return False
    return False

def login_hospital():
    global current_hospital_id
    email = entry_login_email.get()
    password = entry_login_password.get()

    if check_hospital_credentials(email, password):
        current_hospital_id = email  # ✅ Save logged-in hospital
        messagebox.showinfo("Login Success", "Welcome!")
        show_frame("hospital_dashboard")
    else:
        messagebox.showerror("Login Failed", "Invalid credentials")

tk.Button(frame_login, text="Login", command=login_hospital,
          font=("Arial", 12), bg="#4CAF50", fg="white", width=20).pack(pady=10)
tk.Button(frame_login, text="Back", command=lambda: show_frame("nav"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack()

# --------------------- Hospital Dashboard ---------------------
frame_hospital_dashboard = tk.Frame(window, bg="white")
frames["hospital_dashboard"] = frame_hospital_dashboard

tk.Label(frame_hospital_dashboard, text="          Hospital Dashboard          ", font=("Helvetica", 18, "bold"), bg="white", fg="#00796B").pack(pady=20)
tk.Button(frame_hospital_dashboard, text="Register Donor", command=lambda: show_frame("donor"), **button_style).pack(pady=10)

tk.Button(frame_hospital_dashboard, text="Register Recipient", command=lambda: show_frame("recipient"), **button_style).pack(pady=10)

tk.Button(frame_hospital_dashboard, text="View Donors", command=lambda: (load_donors(), show_frame("view_donors")), **button_style).pack(pady=10)
tk.Button(
    frame_hospital_dashboard,
    text="View Recipients",
    command=lambda: view_recipients(filter_by_hospital=True),
    **button_style
).pack(pady=10)

tk.Button(frame_hospital_dashboard, text="Export Recipients", command=export_recipients_to_csv, **button_style).pack(pady=10)
tk.Button(frame_hospital_dashboard, text="Search Donors", command=lambda: show_frame("search_donors_hospital"),
          **button_style).pack(pady=10)
tk.Button(frame_hospital_dashboard, text="Match Donor to Recipients",
          command=lambda: show_frame("match_donor"),
          **button_style).pack(pady=10)

tk.Button(frame_hospital_dashboard, text="Logout", command=lambda: show_frame("nav"), **button_style).pack(pady=10)
#match donor to recipients
# The function must be defined after entry_match_donor_id is created.
# Move this function definition below the creation of entry_match_donor_id in the "Match Donor to Recipients Frame" section.
# ...existing code...

# --------------------- Match Donor to Recipients Frame ---------------------
frame_match_donor = tk.Frame(window, bg="white")
frames["match_donor"] = frame_match_donor

tk.Label(frame_match_donor, text="Match Donor to Recipients", font=("Helvetica", 16, "bold"),
         bg="white", fg="#00796B").pack(pady=20)

tk.Label(frame_match_donor, text="Enter Donor ID", bg="white").pack()
entry_match_donor_id = tk.Entry(frame_match_donor, font=("Arial", 12))
entry_match_donor_id.pack(pady=5)

match_result_text = tk.Text(frame_match_donor, width=100, height=15)
match_result_text.pack(pady=10)

# --- AI-Integrated Matching Function ---
# ...existing code...

def ai_match_donor_to_recipients():
    donor_id = entry_match_donor_id.get().strip()
    match_result_text.delete("1.0", tk.END)
    donor_data = None

    try:
        with open("donors.csv", "r") as file:
            for row in csv.reader(file):
                if row and row[0] == donor_id:
                    donor_data = row
                    break
    except FileNotFoundError:
        match_result_text.insert("end", "donors.csv not found.\n")
        return

    if not donor_data:
        match_result_text.insert("end", "Donor ID not found.\n")
        return

    donor_blood = donor_data[3]
    donor_organ = donor_data[4].lower()
    donor_pin = donor_data[7]
    donor_city = donor_data[5]
    donor_state = donor_data[6]

    # Load your trained model
    try:
        model = joblib.load("model.pkl")
    except Exception as e:
        match_result_text.insert("end", f"AI model not found or error loading: {e}\n")
        return

    matches = []
    try:
        with open("recipients.csv", "r") as file:
            for row in csv.reader(file):
                if len(row) >= 13:
                    name, age, blood, organ, urgency, pin, city, state, phone, email, hospital_id, recipient_id, reg_datetime = row

                    if hospital_id != current_hospital_id:
                        continue

                    # Feature engineering: convert to numeric features for the model
                    blood_match = int(blood == donor_blood)
                    organ_match = int(organ.lower() == donor_organ)
                    pin_match = int(pin == donor_pin)
                    urgency_score = {"high": 2, "medium": 1, "low": 0}.get(urgency.lower(), 0)
                    city_match = int(city.lower() == donor_city.lower())
                    state_match = int(state.lower() == donor_state.lower())

                    features = np.array([[blood_match, organ_match, pin_match, urgency_score, city_match, state_match]])
                    prob = model.predict_proba(features)[0][1]  # Probability of match

                    if prob > 0.5:  # You can adjust this threshold
                        matches.append((prob, name, age, organ, urgency, pin, city, phone, email, recipient_id, reg_datetime))

        if matches:
            matches.sort(reverse=True)  # Highest probability first
            for prob, name, age, organ, urgency, pin, city, phone, email, recipient_id, reg_datetime in matches:
                match_result_text.insert("end",
                    f"AI Match Probability: {prob:.2f} | Recipient: {name} | Age: {age} | Organ: {organ} | Urgency: {urgency} | "
                    f"PIN: {pin} | City: {city} | Registered: {reg_datetime}\nPhone: {phone} | Email: {email} | ID: {recipient_id}\n\n")
        else:
            match_result_text.insert("end", "No strong AI matches found for this donor.\n")

    except FileNotFoundError:
        match_result_text.insert("end", "recipients.csv not found.\n")
# ...existing code...
tk.Button(frame_match_donor , text="Back", command=lambda: show_frame("hospital_dashboard"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack(pady=10)

#---------------------Hospital Donor Search
frame_search_donors_hospital = tk.Frame(window, bg="white")
frames["search_donors_hospital"] = frame_search_donors_hospital

tk.Label(frame_search_donors_hospital, text="Search Donors", font=("Helvetica", 16, "bold"),
         bg="white", fg="#00695C").pack(pady=20)

tk.Label(frame_search_donors_hospital, text="Organ", bg="white").pack()
entry_search_organ = tk.Entry(frame_search_donors_hospital, font=("Arial", 12))
entry_search_organ.pack(pady=5)

tk.Label(frame_search_donors_hospital, text="Blood Group", bg="white").pack()
entry_search_blood = tk.Entry(frame_search_donors_hospital, font=("Arial", 12))
entry_search_blood.pack(pady=5)

tk.Label(frame_search_donors_hospital, text="City", bg="white").pack()
entry_search_city = tk.Entry(frame_search_donors_hospital, font=("Arial", 12))
entry_search_city.pack(pady=5)

def search_donors_by_hospital():
    try:
        with open("donors.csv", "r") as file:
            lines = file.readlines()

        results = []
        for line in lines:
            fields = line.strip().split(",")
            if len(fields) < 13:
                continue  # skip incomplete lines
            donor_id, name, age, blood, organ, city, state, pin, phone, email, hospital_email, reg_datetime = (
                fields[0], fields[1], fields[2], fields[3], fields[4], fields[5], fields[6], fields[7], fields[8], fields[9], fields[10], fields[12]
            )

            if hospital_email != current_hospital_id:
                continue  # Only their own donors

            match_organ = entry_search_organ.get().strip().lower() in organ.lower() if entry_search_organ.get() else True
            match_blood = entry_search_blood.get().strip().lower() in blood.lower() if entry_search_blood.get() else True
            match_city = entry_search_city.get().strip().lower() in city.lower() if entry_search_city.get() else True

            if match_organ and match_blood and match_city:
                results.append(f"ID: {donor_id} | Name: {name} | Blood: {blood} | Organ: {organ} | City: {city} | Hospital: {hospital_email} | Registered: {reg_datetime}")

        result_text.delete(1.0, tk.END)
        if results:
            result_text.insert(tk.END, "\n".join(results))
        else:
            result_text.insert(tk.END, "No matching donors found.")

    except Exception as e:
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, f"Error reading donor data: {e}")


tk.Button(frame_search_donors_hospital, text="Search", command=search_donors_by_hospital,
          font=("Arial", 12), bg="#4CAF50", fg="white", width=20).pack(pady=10)

result_text = tk.Text(frame_search_donors_hospital, width=100, height=15)
result_text.pack(pady=10)

tk.Button(frame_search_donors_hospital, text="Back", command=lambda: show_frame("hospital_dashboard"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack(pady=10)

# ------------------- Donor Registration Frame ---------------------
frame_donor = tk.Frame(window, bg="white")
frames["donor"] = frame_donor


tk.Label(frame_donor, text="Donor Registration", font=("Helvetica", 16, "bold"), bg="white", fg="#00796B").pack(pady=20)

# Donor Name
tk.Label(frame_donor, text="Name", bg="white").pack()
entry_donor_name = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_name.pack(pady=5)

# Age
tk.Label(frame_donor, text="Age", bg="white").pack()
entry_donor_age = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_age.pack(pady=5)

# Blood Group
tk.Label(frame_donor, text="Blood Group", bg="white").pack()
entry_donor_blood = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_blood.pack(pady=5)

# Organ
tk.Label(frame_donor, text="Organ Donating", bg="white").pack()
entry_donor_organ = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_organ.pack(pady=5)

# PIN Code
tk.Label(frame_donor, text="PIN Code", bg="white").pack()
entry_donor_pin = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_pin.pack(pady=5)
# Phone Number
tk.Label(frame_donor, text="Phone Number", bg="white").pack()
entry_donor_phone = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_phone.pack(pady=5)

# Email
tk.Label(frame_donor, text="Email", bg="white").pack()
entry_donor_email = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_email.pack(pady=5)

# City
tk.Label(frame_donor, text="City", bg="white").pack()
entry_donor_city = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_city.pack(pady=5)

# State
tk.Label(frame_donor, text="State", bg="white").pack()
entry_donor_state = tk.Entry(frame_donor, font=("Arial", 12))
entry_donor_state.pack(pady=5)

# Save Donor Function
def register_donor():
    global current_hospital_id
    name = entry_donor_name.get()
    age = entry_donor_age.get()
    blood = entry_donor_blood.get()
    organ = entry_donor_organ.get()
    pin = entry_donor_pin.get()
    city = entry_donor_city.get()
    state = entry_donor_state.get()
    phone = entry_donor_phone.get()
    email = entry_donor_email.get()
    reg_datetime = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    donor_id = "D" + str(uuid.uuid4())[:8]  # Generate a new donor ID each time

    if not all([name, age, blood, organ, pin, city, state, phone, email]):
        messagebox.showerror("Error", "Please fill all fields.")
        return
    if not current_hospital_id:
        messagebox.showerror("Error", "Hospital not logged in.")
        return

    with open("donors.csv", "a") as f:
        f.write(f"{donor_id},{name},{age},{blood},{organ},{city},{state},{pin},{phone},{email},{current_hospital_id},{reg_datetime}\n")

    messagebox.showinfo("Success", f"Donor Registered Successfully!\nDonor ID: {donor_id}")
    show_frame("hospital_dashboard")
tk.Button(frame_donor, text="Submit", command=register_donor,
          font=("Arial", 12), bg="#4CAF50", fg="white", width=20).pack(pady=10)

tk.Button(frame_donor, text="Back", command=lambda: show_frame("hospital_dashboard"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack(pady=5)
#----------recipient registration form

# --------------------- Recipient Registration Frame ---------------------
import uuid
import datetime
from backend import save_recipient

frame_recipient = tk.Frame(window, bg="white")
frames["recipient"] = frame_recipient

tk.Label(frame_recipient, text="Register Recipient", font=("Helvetica", 16, "bold"), bg="white", fg="#00695C").pack(pady=20)

tk.Label(frame_recipient, text="Name", bg="white").pack()
entry_name = tk.Entry(frame_recipient, font=("Arial", 12))
entry_name.pack(pady=5)

tk.Label(frame_recipient, text="Age", bg="white").pack()
entry_age = tk.Entry(frame_recipient, font=("Arial", 12))
entry_age.pack(pady=5)


tk.Label(frame_recipient, text="Organ Needed", bg="white").pack()
entry_organ = tk.Entry(frame_recipient, font=("Arial", 12))
entry_organ.pack(pady=5)

# Email
tk.Label(frame_recipient, text="Email", bg="white").pack()
entry_email = tk.Entry(frame_recipient, font=("Arial", 12))
entry_email.pack(pady=5)
# Phone Number
tk.Label(frame_recipient, text="Phone Number", bg="white").pack()
entry_phone = tk.Entry(frame_recipient, font=("Arial", 12))
entry_phone.pack(pady=5)

# Email (already added earlier, just ensure it's in place)

tk.Label(frame_recipient, text="PIN Code", bg="white").pack()
entry_pin = tk.Entry(frame_recipient, font=("Arial", 12))
entry_pin.pack(pady=5)

tk.Label(frame_recipient, text="City", bg="white").pack()
entry_city = tk.Entry(frame_recipient, font=("Arial", 12))
entry_city.pack(pady=5)

tk.Label(frame_recipient, text="State", bg="white").pack()
entry_state = tk.Entry(frame_recipient, font=("Arial", 12))
entry_state.pack(pady=5)
#bloodgroup
# Blood Group Dropdown
tk.Label(frame_recipient, text="Blood Group", bg="white").pack()
blood_group_var = tk.StringVar()
blood_group_dropdown = tk.OptionMenu(frame_recipient, blood_group_var, "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")
blood_group_dropdown.config(font=("Arial", 12), width=20)
blood_group_dropdown.pack(pady=5)
# Urgency Dropdown
tk.Label(frame_recipient, text="Urgency Level", bg="white").pack()
urgency_var = tk.StringVar()
urgency_dropdown = tk.OptionMenu(frame_recipient, urgency_var, "High", "Medium", "Low")
urgency_dropdown.config(font=("Arial", 12), width=20)
urgency_dropdown.pack(pady=5)
def register_recipient():
    global current_hospital_id
    name = entry_name.get()
    age = entry_age.get()
    blood_group = blood_group_var.get()
    organ_needed = entry_organ.get()
    urgency = urgency_var.get()
    pin = entry_pin.get()
    city = entry_city.get()
    state = entry_state.get()
    phone = entry_phone.get()
    email = entry_email.get()
    reg_datetime = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # <-- Add this

    if not all([name, age, blood_group, organ_needed, urgency, pin, city, state, phone, email]):
        messagebox.showerror("Error", "Please fill all fields.")
        return

    if not current_hospital_id:
        messagebox.showerror("Error", "Hospital not logged in.")
        return

    import uuid
    recipient_id = "R" + str(uuid.uuid4())[:8]

    with open("recipients.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            name, age, blood_group, organ_needed, urgency, pin,
            city, state, phone, email, current_hospital_id, recipient_id, reg_datetime  # <-- Add reg_datetime
        ])

    messagebox.showinfo("Success", "Recipient Registered!")
    show_frame("hospital_dashboard")
tk.Button(frame_recipient, text="Submit", command=register_recipient,
          font=("Arial", 12), bg="#4CAF50", fg="white", width=20).pack(pady=10)

tk.Button(frame_recipient, text="Back", command=lambda: show_frame("hospital_dashboard"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack(pady=5)

# --------------------- View Recipients Frame ---------------------
def view_recipients(filter_by_hospital=False, hospital_filter_email=None):
    if "view_recipients" in frames:
        frames["view_recipients"].destroy()

    frame_view = tk.Frame(window, bg="white")
    frames["view_recipients"] = frame_view
    frame_view.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame_view, text="Recipient Records", font=("Helvetica", 16, "bold"),
             bg="white", fg="#00695C").pack(pady=10)

    # Scrollable Text Area
    text_frame = tk.Frame(frame_view)
    text_frame.pack()

    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side="right", fill="y")

    text_box = tk.Text(text_frame, wrap="word", font=("Arial", 11),
                       width=100, height=20, yscrollcommand=scrollbar.set)
    text_box.pack(side="left", fill="both")
    scrollbar.config(command=text_box.yview)

    # Build hospital email → name map
    hospital_map = {}
    try:
        with open("hospitals.csv", "r") as hosp_file:
            for row in csv.reader(hosp_file):
                if len(row) >= 2:
                    hospital_map[row[1]] = row[0]
    except FileNotFoundError:
        pass

    # Load recipients with phone field
    try:
        with open("recipients.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 13:  # Now expect 13 columns
                    name = row[0]
                    age = row[1]
                    blood = row[2]
                    organ = row[3]
                    urgency = row[4]
                    pin = row[5]
                    city = row[6]
                    state = row[7]
                    phone = row[8]
                    email = row[9]
                    hospital_id = row[10]
                    recipient_id = row[11]
                    reg_datetime = row[12]

                    if filter_by_hospital and hospital_id != current_hospital_id:
                        continue
                    if hospital_filter_email and hospital_id != hospital_filter_email:
                        continue

                    hospital_name = hospital_map.get(hospital_id, "Unknown Hospital")

                    text_box.insert("end",
                        f"Name: {name} | Age: {age} | Blood: {blood} | Organ: {organ} | "
                        f"Urgency: {urgency} | City: {city} | State: {state} | "
                        f"Phone: {phone} | Email: {email} | Hospital: {hospital_name} | ID: {recipient_id} | Registered: {reg_datetime}\n\n"
                    )
    except FileNotFoundError:
        text_box.insert("end", "No recipient data found.")

    # Back button
    if filter_by_hospital:
        back_to = "hospital_dashboard"
    elif hospital_filter_email:
        back_to = "admin_dashboard"
    else:
        back_to = "admin_dashboard"

    tk.Button(frame_view, text="Back", command=lambda: show_frame(back_to),
              font=("Arial", 12), bg="#f44336", fg="white", width=20).pack(pady=10)
# --------------------- View Donors Frame ---------------------
frame_view_donors = tk.Frame(window, bg="white")
frames["view_donors"] = frame_view_donors

tk.Label(frame_view_donors, text="Donor Records", font=("Helvetica", 16, "bold"),
         bg="white", fg="#00796B").pack(pady=20)

donor_text = tk.Text(frame_view_donors, width=100, height=20, font=("Courier", 10))
donor_text.pack()

def load_donors():
    donor_text.delete(1.0, tk.END)
    try:
        with open("donors.csv", "r") as file:
            lines = file.readlines()
            if not lines:
                donor_text.insert(tk.END, "No donor records found.\n")
                return
            for line in lines:
                fields = line.strip().split(",")
                if len(fields) < 13:
                    continue
                donor_text.insert(tk.END, f"ID: {fields[0]} | Name: {fields[1]} | Age: {fields[2]} | Blood: {fields[3]} | Organ: {fields[4]} | City: {fields[5]} | State: {fields[6]} | PIN: {fields[7]} | Phone: {fields[8]} | Email: {fields[9]} | Hospital: {fields[10]} | Registered: {fields[12]}\n")
    except FileNotFoundError:
        donor_text.insert(tk.END, "No donor data found.\n")

tk.Button(frame_view_donors, text="Back", command=lambda: show_frame("hospital_dashboard"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack(pady=10)


#ADMIN DASHBOARD
# --------------------- Admin Dashboard Frame ---------------------
frame_admin_dashboard = tk.Frame(window, bg="white")
frames["admin_dashboard"] = frame_admin_dashboard

tk.Label(frame_admin_dashboard, text="          Admin Dashboard          ", font=("Helvetica", 18, "bold"),
         bg="white", fg="#00796B").pack(pady=20)
tk.Button(frame_admin_dashboard, text="Register Hospital", command=lambda: show_frame("register"), **button_style).pack(pady=10)
tk.Button(frame_admin_dashboard, text="View Donors", command=lambda: (load_donors(), show_frame("view_donors")), **button_style).pack(pady=10)
tk.Button(frame_admin_dashboard, text="Export Donors to CSV",
          command=export_donors_to_csv, **button_style).pack(pady=10)
def show_hospital_recipient_selector():
    # destroy if exists
    if "select_hospital_frame" in frames:
        frames["select_hospital_frame"].destroy()

    select_frame = tk.Frame(window, bg="white")
    frames["select_hospital_frame"] = select_frame
    select_frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(select_frame, text="Select Hospital", font=("Helvetica", 14), bg="white", fg="#00796B").pack(pady=10)

    options = []
    try:
        with open("hospitals.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 2:
                    options.append(row[1])  # use email as unique ID
    except FileNotFoundError:
        messagebox.showerror("Error", "hospitals.csv not found")
        return

    hospital_var = tk.StringVar()
    if options:
        hospital_var.set(options[0])

    tk.OptionMenu(select_frame, hospital_var, *options).pack(pady=10)

    tk.Button(select_frame, text="View Recipients", font=("Arial", 12),
              bg="#00796B", fg="white", width=25,
              command=lambda: view_recipients(hospital_filter_email=hospital_var.get())).pack(pady=10)

    tk.Button(select_frame, text="Back", font=("Arial", 12),
              bg="#f44336", fg="white", width=20,
              command=lambda: show_frame("admin_dashboard")).pack(pady=10)

tk.Button(frame_admin_dashboard, text="Export Recipients to CSV", command=export_recipients_to_csv, **button_style).pack(pady=10)
tk.Button(frame_admin_dashboard, text="Search Donors",
          command=lambda: show_frame("search_donors_admin"),
          **button_style).pack(pady=10)
tk.Button(frame_admin_dashboard, text="View All Recipients",
          command=lambda: view_recipients(filter_by_hospital=False), **button_style).pack(pady=10)

tk.Button(frame_admin_dashboard, text="View by Hospital",
          command=show_hospital_recipient_selector, **button_style).pack(pady=10)
# Admin Match Donor to Recipients
frame_match_admin = tk.Frame(window, bg="white")
frames["match_admin"] = frame_match_admin

tk.Label(frame_match_admin, text="Match Donor to Recipients (All Hospitals)", font=("Helvetica", 16, "bold"),
         bg="white", fg="#00796B").pack(pady=20)

tk.Label(frame_match_admin, text="Enter Donor ID", bg="white").pack()
entry_donor_id_admin = tk.Entry(frame_match_admin, font=("Arial", 12))
entry_donor_id_admin.pack(pady=5)

match_text_admin = tk.Text(frame_match_admin, width=100, height=20)
match_text_admin.pack(pady=10)

def match_donor_admin():
    donor_id = entry_donor_id_admin.get().strip()
    match_text_admin.delete("1.0", tk.END)
    donor = None

    try:
        with open("donors.csv", "r") as file:
            for row in csv.reader(file):
                if row and row[0] == donor_id:
                    donor = row
                    break
    except FileNotFoundError:
        match_text_admin.insert("end", "donors.csv not found.\n")
        return

    if not donor:
        match_text_admin.insert("end", "Donor ID not found.\n")
        return

    donor_blood, donor_organ, donor_city, donor_state, donor_pin = donor[3], donor[4].lower(), donor[5], donor[6], donor[7]
    donor_phone = donor[8]
    donor_email = donor[9]

    hospital_map = load_hospital_map()

    try:
        with open("recipients.csv", "r") as file:
            for row in csv.reader(file):
                if len(row) >= 12:
                    name, age, blood, organ, urgency, pin, city, state, phone, email, hospital_id, recipient_id = row
                    hospital_name = hospital_map.get(hospital_id, "Unknown")

                    if blood == donor_blood and organ.lower() == donor_organ and pin == donor_pin:
                        match_text_admin.insert("end", 
                            f"Recipient: {name} | Age: {age} | Organ: {organ} | Urgency: {urgency} | PIN: {pin}\n"
                            f"Recipient Phone: {phone} | Recipient Email: {email}\n"
                            f"Hospital: {hospital_name} | Hospital Email: {hospital_id}\n"
                            f"Donor Phone: {donor_phone} | Donor Email: {donor_email}\n\n")
    except FileNotFoundError:
        match_text_admin.insert("end", "recipients.csv not found.\n")
tk.Button(frame_match_admin, text="Match", command=match_donor_admin,
          font=("Arial", 12), bg="#4CAF50", fg="white", width=20).pack(pady=5)

tk.Button(frame_match_admin, text="Back", command=lambda: show_frame("admin_dashboard"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack(pady=5)
# Admin Logout Button
tk.Button(frame_admin_dashboard, text="Logout", command=lambda: show_frame("nav"), **button_style).pack(pady=10)
# -----------Create Admin Search Frame
frame_search_donors_admin = tk.Frame(window, bg="white")
frames["search_donors_admin"] = frame_search_donors_admin

tk.Label(frame_search_donors_admin, text="Search Donors (Admin)", font=("Helvetica", 16, "bold"),
         bg="white", fg="#00695C").pack(pady=20)

tk.Label(frame_search_donors_admin, text="Hospital Email", bg="white").pack()
entry_admin_search_hospital = tk.Entry(frame_search_donors_admin, font=("Arial", 12))
entry_admin_search_hospital.pack(pady=5)

tk.Label(frame_search_donors_admin, text="Organ", bg="white").pack()
entry_admin_search_organ = tk.Entry(frame_search_donors_admin, font=("Arial", 12))
entry_admin_search_organ.pack(pady=5)

tk.Label(frame_search_donors_admin, text="Blood Group", bg="white").pack()
entry_admin_search_blood = tk.Entry(frame_search_donors_admin, font=("Arial", 12))
entry_admin_search_blood.pack(pady=5)

tk.Label(frame_search_donors_admin, text="City", bg="white").pack()
entry_admin_search_city = tk.Entry(frame_search_donors_admin, font=("Arial", 12))
entry_admin_search_city.pack(pady=5)

admin_donor_result_text = tk.Text(frame_search_donors_admin, width=100, height=15)
admin_donor_result_text.pack(pady=10)

def search_donors_admin():
    try:
        with open("donors.csv", "r") as file:
            lines = file.readlines()

        results = []
        for line in lines:
            fields = line.strip().split(",")
            if len(fields) < 13:
                continue
            donor_id, name, age, blood, organ, city, state, pin, phone, email, hospital_email, reg_datetime = (
                fields[0], fields[1], fields[2], fields[3], fields[4], fields[5], fields[6], fields[7], fields[8], fields[9], fields[10], fields[12]
            )

            match_hosp = entry_admin_search_hospital.get().strip().lower() in hospital_email.lower() if entry_admin_search_hospital.get() else True
            match_organ = entry_admin_search_organ.get().strip().lower() in organ.lower() if entry_admin_search_organ.get() else True
            match_blood = entry_admin_search_blood.get().strip().lower() in blood.lower() if entry_admin_search_blood.get() else True
            match_city = entry_admin_search_city.get().strip().lower() in city.lower() if entry_admin_search_city.get() else True

            if match_hosp and match_organ and match_blood and match_city:
                results.append(f"ID: {donor_id} | Name: {name} | Blood: {blood} | Organ: {organ} | City: {city} | Hospital: {hospital_email} | Registered: {reg_datetime}")

        admin_donor_result_text.delete(1.0, tk.END)
        if results:
            admin_donor_result_text.insert(tk.END, "\n".join(results))
        else:
            admin_donor_result_text.insert(tk.END, "No matching donors found.")

    except Exception as e:
        admin_donor_result_text.delete(1.0, tk.END)
        admin_donor_result_text.insert(tk.END, f"Error reading donor data: {e}")
tk.Button(frame_search_donors_admin, text="Search", command=search_donors_admin,
          font=("Arial", 12), bg="#4CAF50", fg="white", width=20).pack(pady=10)

tk.Button(frame_search_donors_admin, text="Back", command=lambda: show_frame("admin_dashboard"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack(pady=10)

# #--------------------- Admin Login Frame ---------------------
frame_admin_login = tk.Frame(window, bg="white")
frames["admin_login"] = frame_admin_login

tk.Label(frame_admin_login, text="Username", bg="white").pack()
entry_admin_user = tk.Entry(frame_admin_login, font=("Arial", 12))
entry_admin_user.pack(pady=5)

tk.Label(frame_admin_login, text="Password", bg="white").pack()
entry_admin_pass = tk.Entry(frame_admin_login, show="*", font=("Arial", 12))
entry_admin_pass.pack(pady=5)

def login_admin():
    username = entry_admin_user.get()
    password = entry_admin_pass.get()

    # Hardcoded simple check for demo
    if username == "admin" and password == "admin123":
        messagebox.showinfo("Login Success", "Welcome Admin!")
        show_frame("admin_dashboard")
    else:
        messagebox.showerror("Login Failed", "Invalid credentials.")

tk.Button(frame_admin_login, text="Login", command=login_admin,
          font=("Arial", 12), bg="#4CAF50", fg="white", width=20).pack(pady=10)

tk.Button(frame_admin_login, text="Back", command=lambda: show_frame("nav"),
          font=("Arial", 12), bg="#f44336", fg="white", width=20).pack()
#
# --------------------- Start Program ---------------------
if __name__ == "__main__":
    show_frame("nav")
    window.mainloop()
