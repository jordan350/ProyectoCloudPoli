import csv

# File name
file_name = "cars.csv"

# CSV headers
headers = ["id", "brand", "model", "year", "type", "color", "price_usd"]

# Data
car_data = [
    [1, "Toyota", "Corolla", 2021, "Sedan", "White", 21000],
    [2, "Honda", "Civic", 2022, "Sedan", "Black", 23000],
    [3, "Ford", "Mustang", 2023, "Sports", "Red", 45000],
    [4, "Chevrolet", "Silverado", 2020, "Pickup", "Gray", 35000],
    [5, "Tesla", "Model 3", 2024, "Electric", "Blue", 42000],
    [6, "BMW", "X5", 2021, "SUV", "White", 58000],
    [7, "Nissan", "Altima", 2023, "Sedan", "Silver", 25000],
    [8, "Jeep", "Wrangler", 2022, "SUV", "Green", 40000],
    [9, "Mazda", "CX-5", 2024, "SUV", "Black", 32000],
    [10, "Audi", "A4", 2023, "Sedan", "Gray", 48000]
]

# Create the CSV file
with open(file_name, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(car_data)

print(f"✅ File '{file_name}' created successfully.")