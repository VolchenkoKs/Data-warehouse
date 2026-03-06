import csv
import random
import os
from faker import Faker
from datetime import datetime, timedelta
import pandas as pd

fake = Faker('pl_PL')

os.makedirs("data_t1", exist_ok=True)
os.makedirs("data_t2", exist_ok=True)

used_phones = set()
used_plates = set()
used_pesels = set()

num_customers = 100_000
num_vehicles = 10_000
num_rentals = 1_000_000
num_payments = 1_000_000
num_suppliers = 30
num_city_branches = 20
num_employees = 500
num_managers = 40
num_promotions = 50_000

num_new_rentals = 300_000
num_new_payments = 300_000

date_start = datetime(2018, 10, 1)
date_t1_end = datetime(2025, 10, 1)
date_t2_end = datetime(2025, 10, 8)
categories = ["sedan", "coupe", "SUV", "hatchback", "minivan", "electric"]

POLISH_CITIES = [
    "Warszawa", "Kraków", "Łódź", "Wrocław", "Poznań", "Gdańsk", "Szczecin",
    "Bydgoszcz", "Lublin", "Białystok", "Katowice", "Gdynia", "Częstochowa",
    "Radom", "Toruń", "Rzeszów", "Sosnowiec", "Kielce", "Gliwice", "Olsztyn"
]
REGIONS = [
    "Mazowieckie",      # Warszawa
    "Małopolskie",      # Kraków
    "Łódzkie",          # Łódź
    "Dolnośląskie",     # Wrocław
    "Wielkopolskie",    # Poznań
    "Pomorskie",        # Gdańsk
    "Zachodniopomorskie",# Szczecin
    "Kujawsko-Pomorskie",# Bydgoszcz
    "Lubelskie",        # Lublin
    "Podlaskie",        # Białystok
    "Śląskie",          # Katowice
    "Pomorskie",        # Gdynia
    "Śląskie",          # Częstochowa
    "Mazowieckie",      # Radom
    "Kujawsko-Pomorskie",# Toruń
    "Podkarpackie",     # Rzeszów
    "Śląskie",          # Sosnowiec
    "Świętokrzyskie",   # Kielce
    "Śląskie",          # Gliwice
    "Warmińsko-Mazurskie", # Olsztyn
    "Zachodniopomorskie",  # Koszalin
    "Warmińsko-Mazurskie", # Elbląg
    "Małopolskie"           # Tarnów
]
CAR_SUPPLIERS = [
    "Toyota", "Volkswagen", "Skoda", "Ford", "Hyundai", "Kia", "BMW", "Mercedes-Benz",
    "Audi", "Renault", "Peugeot", "Opel", "Dacia", "Mazda", "Nissan", "Volvo",
    "Fiat", "Citroen", "Seat", "Suzuki", "Mini", "Honda", "Lexus", "Jeep",
    "Mitsubishi", "Subaru", "Alfa Romeo", "Porsche", "Tesla", "Jaguar"
]
NEW_POLISH_CITIES = ["Koszalin", "Elbląg", "Tarnów"]


def generate_customers(n, start_id=1):
    for i in range(start_id, start_id + n):
        name = fake.first_name()
        surname = fake.last_name()
        email = f"{name.lower()}.{surname.lower()}{i}@gmail.com"
        phone = fake.phone_number().replace(" ", "").replace("-", "")
        while phone in used_phones:
            phone = fake.phone_number().replace(" ", "").replace("-", "")
        used_phones.add(phone)
        
        pesel = str(random.randint(10000000000, 99999999999))
        while pesel in used_pesels:
            pesel = str(random.randint(10000000000, 99999999999))
        used_pesels.add(pesel)
        
        yield {
            "CustomerID": f"CUST{i:07d}",
            "Customer_Name": name,
            "Surname": surname,
            "PESEL": pesel,
            "Age": random.randint(18, 80),
            "Email": email,
            "Phone": phone,
            "RegistrationDate": fake.date_between(start_date=date_start, end_date=date_t1_end),
            "DriverLicense": fake.bothify(text="???######"),
        }

def generate_suppliers():
    for i, brand in enumerate(CAR_SUPPLIERS, start=1):
        yield {
            "SupplierID": i,
            "SupplierName": brand,
            "Email": f"kontakt@{brand.lower().replace(' ', '')}.pl",
            "Phone": f"+48{random.randint(100000000, 999999999)}",
            "Country": "Polska"
        }

def generate_city_branches(cities, start):
    branches_sql = []
    branches_excel = []
    for i, city in enumerate(cities, start=start):
        branch_sql = {
            "BranchID": i,
            "City": city
        }
        branch_excel = {
            "BranchID": i,
            "Branch name": f"Oddział {city}",
            "City": city,
            "Region": REGIONS[i - 1],
            "Adress": fake.street_address(),
            "Postal code": int(fake.postcode().replace("-", ""))
        }
        branches_sql.append(branch_sql)
        branches_excel.append(branch_excel)

    return branches_sql, branches_excel

def generate_vehicles(n, start_id=1):
    for i in range(start_id, start_id + n):
        plate = fake.license_plate()
        while plate in used_plates:
            plate = fake.license_plate()
        used_plates.add(plate)
        yield {
            "VehicleID": i,
            "Category": random.choice(categories),
            "RegistrationNumber": plate,
            "VehicalYear": random.randint(2010, 2025),
            "Mileage": random.randint(20_000, 250_000),
            "SupplierID": random.randint(1, num_suppliers),
            "BranchID": random.randint(1, num_city_branches)
        }

def generate_employees(num_employees, start_id, num_branches, start_date=date_start, end_date=date_t1_end):
    min_birth = datetime(1970, 10, 1)
    max_birth = datetime(2007, 10, 1)
    roles = ["Manager", "Technician", "Support"]
    for i in range(start_id, start_id + num_employees):
        start_date_work = fake.date_between(start_date, end_date)
        end_date_work = (
            fake.date_between(start_date, end_date)
            if random.random() < 0.2 else ""
        )
        yield {
            "EmployeeID": i,
            "EmployeeName": fake.first_name(),
            "Surname": fake.last_name(),
            "Birth": fake.date_between(min_birth, max_birth),
            "Role": random.choice(roles),
            "StartDate": start_date_work,
            "EndDate": end_date_work,
            "BranchID": random.randint(1, num_branches)

        }

def generate_managers(n, start_id=1):
    for i in range(start_id, start_id + n):
        name = fake.first_name()
        surname = fake.last_name()
        email = f"{name.lower()}.{surname.lower()}{i}@cargo.pl"
        phone = fake.phone_number().replace(" ", "").replace("-", "")
        while phone in used_phones:
            phone = fake.phone_number().replace(" ", "").replace("-", "")
        used_phones.add(phone)
        yield {
            "ManagerID": i,
            "Manager_Name": name,
            "Surname": surname,
            "Email": email,
            "Phone": phone,
            "BranchID": random.randint(1, num_city_branches)
        }

def generate_promotions(n=num_promotions, start_id=1):
    for i in range(start_id, start_id + n):
        yield {
            "PromotionID": i,
            "PromotionCode": random.randint(100000, 999999),
            "PromotionPercent": random.randint(5, 30),
            "PromotionStatus": random.choice([0, 1])
        }

def generate_rentals(num_rentals, num_customers, num_vehicles, start_id=1, start_date=date_start, end_date=date_t1_end):
    for i in range(start_id, start_id + num_rentals):
        start_time = fake.date_time_between(start_date=start_date, end_date=end_date)
        duration_hours = random.randint(1, 72)
        end_time = start_time + timedelta(hours=duration_hours)
        yield {
            "RentalID": i,
            "StartTime": start_time.isoformat(sep=' '),
            "EndTime": end_time.isoformat(sep=' '),
            "Duration": duration_hours,
            "Distance": round(random.uniform(5, 500), 2),
            "VehicleID": random.randint(1, num_vehicles),
            "CustomerID": f"CUST{random.randint(1, num_customers):07d}",
            "PromotionID": random.randint(1, num_promotions)
        }

def generate_payments(num_payments, rental_max_id, start_date=date_start, end_date=date_t1_end):
    types = ["Credit Card", "Debit Card", "Transfer"]
    for i in range(1, num_payments + 1):
        yield {
            "PaymentID": i,
            "PaymentDate": fake.date_time_between(start_date=start_date, end_date=end_date).isoformat(sep=' '),
            "PaymentType": random.choice(types),
            "PaymentAmount": round(random.uniform(50, 5000), 2),
            "RentalID": random.randint(1, rental_max_id)
        }

def save_bulk(path, generator, fieldnames):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="|")
        for row in generator:
            writer.writerow(row)

print("Generuję dane CarSharing T1...")

branches_t1_sql, branches_t1_excel = list(generate_city_branches(POLISH_CITIES, 1))
branches_t2_sql, branches_t2_excel = list(generate_city_branches(NEW_POLISH_CITIES, 21))
employees = list(generate_employees(num_employees, 1, num_city_branches))

df_branches = pd.DataFrame(branches_t1_excel)
df_employees = pd.DataFrame(employees)

with pd.ExcelWriter("branches_and_employees.xlsx") as writer:
    df_branches.to_excel(writer, sheet_name="City branches", index=False)
    df_employees.to_excel(writer, sheet_name="Employees", index=False)

print("✅ Wygenerowano plik: branches_and_employees.xlsx")

changed_ids = random.sample(range(len(employees)), 5)
print("Zmieniam dane dla klientów:")
for idx in changed_ids:
    cust = employees[idx]
    if cust["EndDate"] == "":
        cust["EndDate"] = fake.date_between(date_t1_end, date_t2_end)
    print("   ", cust["EmployeeID"])

cust2 = branches_t1_excel[3]
cust2["Adress"] = fake.street_address()
cust2["Postal code"] = int(fake.postcode().replace("-", ""))

new_employees = list(generate_employees(20, num_employees+ 1, num_city_branches + 3))
employees_list = list(employees)
combined_employees = employees_list + new_employees
combined_branches = branches_t1_excel + branches_t2_excel
df_branches = pd.DataFrame(combined_branches)
df_employees_t2 = pd.DataFrame(combined_employees)

with pd.ExcelWriter("branches_and_employees_t2.xlsx") as writer:
    df_branches.to_excel(writer, sheet_name="City branches", index=False)
    df_employees_t2.to_excel(writer, sheet_name="Employees", index=False)

print("✅ Wygenerowano plik: branches_and_employees_t2.xlsx")

save_bulk("data_t1/customers.bulk",
          generate_customers(num_customers),
          ["CustomerID", "Customer_Name", "Surname", "PESEL", "Age", "Email", "Phone", "RegistrationDate", "DriverLicense"])

save_bulk("data_t1/suppliers.bulk",
          generate_suppliers(),
          ["SupplierID", "SupplierName", "Email", "Phone", "Country"])

save_bulk("data_t1/city_branches.bulk",
          branches_t1_sql,
          ["BranchID", "City"])

save_bulk("data_t1/managers.bulk",
          generate_managers(num_managers),
          ["ManagerID", "Manager_Name", "Surname", "Email", "Phone", "BranchID"])

save_bulk("data_t1/vehicles.bulk",
          generate_vehicles(num_vehicles),
          ["VehicleID", "Category", "RegistrationNumber", "VehicalYear", "Mileage", "SupplierID", "BranchID"])

save_bulk("data_t1/promotions.bulk",
          generate_promotions(),
          ["PromotionID", "PromotionCode", "PromotionPercent", "PromotionStatus"])

save_bulk("data_t1/rentals.bulk",
          generate_rentals(num_rentals, num_customers, num_vehicles),
          ["RentalID", "StartTime", "EndTime", "Duration", "Distance", "VehicleID", "CustomerID", "PromotionID"])

save_bulk("data_t1/payments.bulk",
          generate_payments(num_payments, num_rentals),
          ["PaymentID", "PaymentDate", "PaymentType", "PaymentAmount", "RentalID"])

print("Dane T1 wygenerowane ✅")


# T2 ---------------------------------------------------------------------------------------------------------------
print("\nGeneruję dane CarSharing T2...")

customers_t1 = []
with open("data_t1/customers.bulk", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter="|", fieldnames=["CustomerID", "Customer_Name", "Surname", "Age", "Email", "Phone", "PESEL", "RegistrationDate", "DriverLicense"])
    for row in reader:
        customers_t1.append(row)

changed_ids = random.sample(range(len(customers_t1)), 50)
print("Zmieniam dane dla klientów:")
for idx in changed_ids:
    cust = customers_t1[idx]
    cust["Phone"] = fake.phone_number().replace(" ", "").replace("-", "")
    if random.random() < 0.5:
        cust["DriverLicense"] = "EXPIRED"
    print("   ", cust["CustomerID"])


new_customers = list(generate_customers(100, start_id=len(customers_t1) + 1))
customers_t2 = customers_t1 + new_customers

save_bulk("data_t2/customers2.bulk", customers_t2,
          ["CustomerID", "Customer_Name", "Surname", "Age", "Email", "Phone", "PESEL", "RegistrationDate", "DriverLicense"])

with open("data_t1/suppliers.bulk", newline="", encoding="utf-8") as f:
    suppliers_t1 = list(csv.DictReader(f, delimiter="|", fieldnames=[
        "SupplierID", "SupplierName", "Email", "Phone", "Country"]))

new_supplier_id = len(suppliers_t1) + 1
new_supplier = {
    "SupplierID": new_supplier_id,
    "SupplierName": "Chevrolet",
    "Email": "kontakt@chevrolet.pl",
    "Phone": f"+48{random.randint(100000000, 999999999)}",
    "Country": "Polska"
}
suppliers_t2 = suppliers_t1 + [new_supplier]

save_bulk("data_t2/suppliers2.bulk", suppliers_t2,
          ["SupplierID", "SupplierName", "Email", "Phone", "Country"])

with open("data_t1/city_branches.bulk", newline="", encoding="utf-8") as f:
    branches_t1 = list(csv.DictReader(f, delimiter="|", fieldnames=[
        "BranchID", "City"]))

new_branches = [
    {"BranchID": len(branches_t1)+1, "City": "Koszalin"},
    {"BranchID": len(branches_t1)+2, "City": "Elbląg"},
    {"BranchID": len(branches_t1)+3, "City": "Tarnów"}
]
branches_t2 = branches_t1 + new_branches

save_bulk("data_t2/city_branches2.bulk", branches_t2,
          ["BranchID", "City"])

with open("data_t1/managers.bulk", newline="", encoding="utf-8") as f:
    managers_t1 = list(csv.DictReader(f, delimiter="|", fieldnames=[
        "ManagerID", "Manager_Name", "Surname", "Email", "Phone", "BranchID"]))

new_managers = list(generate_managers(5, start_id=len(managers_t1) + 1))
managers_t2 = managers_t1 + new_managers

save_bulk("data_t2/managers2.bulk", managers_t2,
          ["ManagerID", "Manager_Name", "Surname", "Email", "Phone", "BranchID"])

with open("data_t1/vehicles.bulk", newline="", encoding="utf-8") as f:
    vehicles_t1 = list(csv.DictReader(f, delimiter="|", fieldnames=[
        "VehicleID", "Category", "RegistrationNumber", "VehicalYear", "Mileage", "SupplierID", "BranchID"]))

new_vehicles = list(generate_vehicles(100, start_id=len(vehicles_t1) + 1))
vehicles_t2 = vehicles_t1 + new_vehicles

save_bulk("data_t2/vehicles2.bulk", vehicles_t2,
          ["VehicleID", "Category", "RegistrationNumber", "VehicalYear", "Mileage", "SupplierID", "BranchID"])

with open("data_t1/promotions.bulk", newline="", encoding="utf-8") as f:
    promotions_t1 = list(csv.DictReader(f, delimiter="|", fieldnames=[
        "PromotionID", "PromotionCode", "PromotionPercent", "PromotionStatus"]))

new_promotions = list(generate_promotions(20, start_id=len(promotions_t1) + 1))
promotions_t2 = promotions_t1 + new_promotions

save_bulk("data_t2/promotions2.bulk", promotions_t2,
          ["PromotionID", "PromotionCode", "PromotionPercent", "PromotionStatus"])

# rentals + 300k
with open("data_t1/rentals.bulk", newline="", encoding="utf-8") as f:
    old_rentals = list(csv.DictReader(f, delimiter="|", fieldnames=["RentalID", "StartTime", "EndTime", "Duration", "Distance", "VehicleID", "CustomerID", "PromotionID"]))

new_rentals = list(generate_rentals(num_new_rentals, num_customers, num_vehicles, start_id=len(old_rentals) + 1, start_date=date_t1_end, end_date=date_t2_end))
combined_rentals = old_rentals + new_rentals
save_bulk("data_t2/rentals2.bulk", combined_rentals,
          ["RentalID", "StartTime", "EndTime", "Duration", "Distance", "VehicleID", "CustomerID", "PromotionID"])

# payments + 300k
with open("data_t1/payments.bulk", newline="", encoding="utf-8") as f:
    old_payments = list(csv.DictReader(f, delimiter="|", fieldnames=["PaymentID", "PaymentDate", "PaymentType", "PaymentAmount", "RentalID"]))

new_payments = list(generate_payments(num_new_payments, len(combined_rentals), start_date=date_t1_end, end_date=date_t2_end))
for i, row in enumerate(new_payments, start=len(old_payments) + 1):
    row["PaymentID"] = i
combined_payments = old_payments + new_payments
save_bulk("data_t2/payments2.bulk", combined_payments,
          ["PaymentID", "PaymentDate", "PaymentType", "PaymentAmount", "RentalID"])

print("Dane T2 wygenerowane ✅")
