import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase
cred = credentials.Certificate("carscloud-firebase-adminsdk-4a0441d95b.json")
firebase_admin.initialize_app(cred)

db = firestore.client()
cars_collection = db.collection("cars")

# ---------------- START CRUD FUNCTIONS ----------------
def add_car():
    car_id = input("Enter car ID: ")
    brand = input("Enter brand: ")
    model = input("Enter model: ")
    year = int(input("Enter year: "))
    car_type = input("Enter type: ")
    color = input("Enter color: ")
    price = float(input("Enter price (USD): "))

    car_data = {
        "id": int(car_id),
        "brand": brand,
        "model": model,
        "year": year,
        "type": car_type,
        "color": color,
        "price_usd": price
    }

    cars_collection.document(car_id).set(car_data)
    print(f"Car {brand} {model} added successfully!\n")


def search_car():
    car_id = input("Enter car ID to search: ")
    doc = cars_collection.document(car_id).get()
    if doc.exists:
        print(f"\n Car found:\n{doc.to_dict()}\n")
    else:
        print("Car not found.\n")


def update_car():
    car_id = input("Enter car ID to update: ")
    doc_ref = cars_collection.document(car_id)
    if not doc_ref.get().exists:
        print("Car not found.\n")
        return

    print("Enter new values (press Enter to skip):")
    updates = {}
    for field in ["brand", "model", "year", "type", "color", "price_usd"]:
        value = input(f"{field}: ")
        if value:
            if field == "year":
                value = int(value)
            elif field == "price_usd":
                value = float(value)
            updates[field] = value

    if updates:
        doc_ref.update(updates)
        print("Car updated successfully!\n")
    else:
        print("No updates made.\n")


def delete_car():
    car_id = input("Enter car ID to delete: ")
    doc_ref = cars_collection.document(car_id)
    if doc_ref.get().exists:
        doc_ref.delete()
        print("Car deleted successfully!\n")
    else:
        print("Car not found.\n")


def list_all_cars():
    print("\n All cars in database:")
    cars = cars_collection.stream()
    for doc in cars:
        print(doc.to_dict())
    print()
# ---------------- END CRUD FUNCTIONS ----------------


# ---------------- MENU ----------------
def main():
    while True:
        print("""
=========================
CAR DATABASE CONSOLE
=========================
1. Add car
2. Search car by ID
3. Update car
4. Delete car
5. List all cars
6. Exit
""")

        choice = input("Select an option (1-6): ")

        if choice == "1":
            add_car()
        elif choice == "2":
            search_car()
        elif choice == "3":
            update_car()
        elif choice == "4":
            delete_car()
        elif choice == "5":
            list_all_cars()
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid option. Try again.\n")

if __name__ == "__main__":
    main()