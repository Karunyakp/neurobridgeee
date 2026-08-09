# train_model.py (run this separately)
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# 🔸 Prepare your dataset
# Example format (you must have this CSV file ready)
# Columns: blood_match, organ_match, pin_match, urgency_score, city_match, state_match, is_match

df = pd.read_csv("matches.csv")  # You must create this matches.csv first with correct format

X = df[["blood_match", "organ_match", "pin_match", "urgency_score", "city_match", "state_match"]]
y = df["is_match"]

# 🔸 Train the model
model = RandomForestClassifier()
model.fit(X, y)

# 🔸 Save the model
joblib.dump(model, "model.pkl")
print("✅ Model trained and saved as model.pkl")
