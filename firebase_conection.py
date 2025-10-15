import csv
import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase
cred = credentials.Certificate("carscloud-firebase-adminsdk-4a0441d95b.json")  
firebase_admin.initialize_app(cred)
db = firestore.client()

# Read CSV file
file_name = "cars.csv"

with open(file_name, mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["id"] = int(row["id"])
        row["year"] = int(row["year"])
        row["price_usd"] = float(row["price_usd"])

        # Add collection: "cars"
        doc_ref = db.collection("cars").document(str(row["id"]))
        doc_ref.set(row)

        print(f"✅ Added car: {row['brand']} {row['model']} ({row['year']})")

print("All data uploaded successfully to Firestore!")