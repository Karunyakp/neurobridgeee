import json
import random
import string
from datetime import datetime

# Load PIN code data from JSON
with open("hospital_data.json", "r") as f:
    pin_data = json.load(f)

# -------------------- Location from PIN -------------------
import requests

def get_location_from_pin(pin):
    if len(pin) != 6 or not pin.isdigit():
        return {"city": "Unknown", "state": "Unknown"}

    try:
        url = f"https://api.postalpincode.in/pincode/{pin}"
        response = requests.get(url, timeout=5)
        data = response.json()
        if data[0]["Status"] == "Success":
            city = data[0]["PostOffice"][0]["District"]
            state = data[0]["PostOffice"][0]["State"]
            return {"city": city, "state": state}
        else:
            return {"city": "Unknown", "state": "Unknown"}
    except Exception:
        return {"city": "Unknown", "state": "Unknown"}

# -------------------- Current Date --------------------
def get_current_date():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# -------------------- Generate Donor ID --------------------
def generate_donor_id():
    return "DNR" + ''.join(random.choices(string.digits, k=6))

# -------------------- Generate Recipient ID --------------------
def generate_recipient_id():
    return "RCP" + ''.join(random.choices(string.digits, k=6))
