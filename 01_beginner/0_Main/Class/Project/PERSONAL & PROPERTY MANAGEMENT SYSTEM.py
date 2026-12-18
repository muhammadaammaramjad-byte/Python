# ============================================================
# PROJECT: PERSONAL & PROPERTY MANAGEMENT SYSTEM
# LANGUAGE: PYTHON
# CONCEPT: OBJECT-ORIENTED PROGRAMMING (OOP)
# ============================================================


# ============================================================
# CLASS 1: MAN
# ============================================================

class Man:

    # CLASS ATTRIBUTES (Shared)
    species = "Human"
    default_field = "Not specified"
    total_people = 0

    # CONSTRUCTOR
    def __init__(self, name, age, field, country):

        # INSTANCE ATTRIBUTES (Individual)
        self.name = name
        self.age = age
        self.field = field
        self.country = country

        Man.total_people += 1

    # INSTANCE METHOD
    def info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Field: {self.field}")
        print(f"Country: {self.country}")
        print(f"Species: {self.species}")

    # INSTANCE METHOD
    def update_age(self, new_age):

        if new_age > 0:
            self.age = new_age
            print(f"{self.name}'s age updated.")
        else:
            print("Invalid age!")

    # INSTANCE METHOD
    def update_field(self, new_field):
        self.field = new_field

    # INSTANCE METHOD
    def introduce(self):
        return f"My name is {self.name}. I am a {self.field}."


# ============================================================
# CLASS 2: PROPERTY
# ============================================================

class Property:

    # CLASS ATTRIBUTES
    property_type = "Residential"
    currency = "PKR"
    tax_rate = 0.02

    def __init__(self, owner, address, area, purchase_price):

        # INSTANCE ATTRIBUTES
        self.owner = owner
        self.address = address
        self.area = area
        self.purchase_price = purchase_price

    # INSTANCE METHOD
    def property_info(self):
        print(f"Owner: {self.owner}")
        print(f"Address: {self.address}")
        print(f"Area: {self.area} sq ft")
        print(f"Purchase Price: {self.purchase_price}")

    # INSTANCE METHOD
    def calculate_yearly_tax(self):
        return self.purchase_price * self.tax_rate

    # INSTANCE METHOD
    def update_price(self, new_price):

        if new_price > 0:
            self.purchase_price = new_price
        else:
            print("Invalid property price!")


# ============================================================
# CLASS 3: VEHICLE
# ============================================================

class Vehicle:

    # CLASS ATTRIBUTES
    wheels = 4
    fuel_type = "Petrol"

    def __init__(self, brand, model, year, owner, mileage=0):

        # INSTANCE ATTRIBUTES
        self.brand = brand
        self.model = model
        self.year = year
        self.owner = owner
        self.mileage = mileage

    # INSTANCE METHOD
    def vehicle_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Owner: {self.owner}")
        print(f"Mileage: {self.mileage} km")

    # INSTANCE METHOD
    def drive(self, distance):

        if distance > 0:
            self.mileage += distance
            print(f"Vehicle travelled {distance} km.")
        else:
            print("Invalid distance!")


# ============================================================
# CLASS 4: COMPANY
# ============================================================

class Company:

    # CLASS ATTRIBUTES
    country = "Pakistan"
    company_type = "Private"

    def __init__(self, name, industry, employees=0):

        # INSTANCE ATTRIBUTES
        self.name = name
        self.industry = industry
        self.employees = employees

    # INSTANCE METHOD
    def company_info(self):
        print(f"Company: {self.name}")
        print(f"Industry: {self.industry}")
        print(f"Employees: {self.employees}")
        print(f"Country: {self.country}")

    # INSTANCE METHOD
    def hire(self, number):

        if number > 0:
            self.employees += number
            print(f"{number} employees hired.")
        else:
            print("Invalid employee count!")


# ============================================================
# CLASS 5: BANK ACCOUNT
# ============================================================

class BankAccount:

    # CLASS ATTRIBUTES
    bank_name = "Example Bank"
    currency = "PKR"

    def __init__(self, owner, balance=0):

        # INSTANCE ATTRIBUTES
        self.owner = owner
        self.balance = balance

    # INSTANCE METHOD
    def account_info(self):
        print(f"Owner: {self.owner}")
        print(f"Bank: {self.bank_name}")
        print(f"Balance: {self.balance} {self.currency}")

    # INSTANCE METHOD
    def deposit(self, amount):

        if amount > 0:
            self.balance += amount
            print("Deposit successful!")
        else:
            print("Invalid deposit amount!")

    # INSTANCE METHOD
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount!")

        elif amount > self.balance:
            print("Insufficient balance!")

        else:
            self.balance -= amount
            print("Withdrawal successful!")


# ============================================================
# CREATE OBJECTS: MAN
# ============================================================

person1 = Man("NNoctyra", 25, "Data Scientist", "Pakistan")
person2 = Man("Aammar", 19, "Student", "Pakistan")
person3 = Man("Alex", 30, "Software Engineer", "Japan")


# ============================================================
# CREATE OBJECTS: PROPERTY
# ============================================================

property1 = Property(
    "NNoctyra",
    "Hasilpur",
    2500,
    5000000
)

property2 = Property(
    "Aammar",
    "Bahawalpur",
    1800,
    3500000
)


# ============================================================
# CREATE OBJECTS: VEHICLE
# ============================================================

vehicle1 = Vehicle(
    "Toyota",
    "Corolla",
    2025,
    "NNoctyra",
    15000
)

vehicle2 = Vehicle(
    "Honda",
    "Civic",
    2024,
    "Aammar",
    10000
)


# ============================================================
# CREATE OBJECTS: COMPANY
# ============================================================

company1 = Company("Noctyra Technologies", "Data Science", 10)
company2 = Company("Python Solutions", "Software Development", 5)


# ============================================================
# CREATE OBJECTS: BANK ACCOUNT
# ============================================================

account1 = BankAccount("NNoctyra", 100000)
account2 = BankAccount("Aammar", 50000)


# ============================================================
# MODIFY OBJECT ATTRIBUTES
# ============================================================

person1.age = 26
person2.field = "Data Scientist"

property1.address = "Lahore"
vehicle1.year = 2026

company1.employees = 15


# ============================================================
# CALL INSTANCE METHODS
# ============================================================

print("\n========== PEOPLE ==========")

person1.info()
person2.info()
person3.info()

print("\n========== INTRODUCTION ==========")

print(person1.introduce())
print(person2.introduce())

print("\n========== PROPERTY ==========")

property1.property_info()

print("Yearly Tax:", property1.calculate_yearly_tax())

print("\n========== VEHICLES ==========")

vehicle1.drive(250)
vehicle1.vehicle_info()

print("\n========== COMPANIES ==========")

company1.hire(5)
company1.company_info()

print("\n========== BANK ACCOUNTS ==========")

account1.deposit(10000)
account1.withdraw(5000)
account1.account_info()

print("\n========== CLASS INFORMATION ==========")

print("Total People:", Man.total_people)
print("Default Species:", Man.species)
print("Property Tax Rate:", Property.tax_rate)
print("Vehicle Wheels:", Vehicle.wheels)
print("Bank Name:", BankAccount.bank_name)