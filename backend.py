import csv
import os

HOSPITAL_FILE = "hospitals.csv"

def save_hospital(name, email, password, pin, city, state):
    file_exists = os.path.exists(HOSPITAL_FILE)
    with open(HOSPITAL_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Name", "Email", "Password", "PIN", "City", "State"])
        writer.writerow([name, email, password, pin, city, state])

def check_hospital_credentials(email, password):
    if not os.path.exists(HOSPITAL_FILE):
        return False
    with open(HOSPITAL_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Email"] == email and row["Password"] == password:
                return True
    return False

#donorcsv
#"recipients.csv"
def save_recipient(name, age, blood_group, organ_needed, urgency, city, state, pin, hospital_id, recipient_id, timestamp):
    with open("recipients.csv", "a") as file:
        file.write(f"{recipient_id},{name},{age},{blood_group},{organ_needed},{urgency},{city},{state},{pin},{hospital_id},{timestamp}\n")
