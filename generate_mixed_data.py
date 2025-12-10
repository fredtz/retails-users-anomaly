import csv
import random
from datetime import datetime, timedelta

# Generate mixed data with some valid and some anomalous rows
random.seed(42)

# Number of rows to generate (same as clean data)
n_rows = 1000

# First names and last names for random generation
first_names = [
    "John", "Jane", "Michael", "Sarah", "David", "Emma", "James", "Olivia", "Robert", "Sophia",
    "William", "Isabella", "Joseph", "Ava", "Charles", "Mia", "Thomas", "Charlotte", "Daniel", "Amelia",
    "Matthew", "Harper", "Anthony", "Evelyn", "Mark", "Abigail", "Donald", "Emily", "Steven", "Elizabeth",
    "Paul", "Sofia", "Andrew", "Avery", "Joshua", "Ella", "Kenneth", "Scarlett", "Kevin", "Victoria",
    "Brian", "Aria", "George", "Grace", "Timothy", "Chloe", "Ronald", "Camila", "Jason", "Penelope",
    "Edward", "Riley", "Jacob", "Layla", "Larry", "Lillian", "Jeffrey", "Nora", "Ryan", "Zoey",
    "Nicholas", "Mila", "Gary", "Aubrey", "Eric", "Hannah", "Jonathan", "Lily", "Stephen", "Addison",
    "Larry", "Ellie", "Justin", "Stella", "Scott", "Natalie", "Brandon", "Leah", "Benjamin", "Zoe",
    "Samuel", "Savannah", "Gregory", "Audrey", "Alexander", "Brooklyn", "Frank", "Bella", "Raymond", "Claire"
]

last_names = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
    "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
    "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
    "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts",
    "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker", "Cruz", "Edwards", "Collins", "Reyes",
    "Stewart", "Morris", "Morales", "Murphy", "Cook", "Rogers", "Gutierrez", "Ortiz", "Morgan", "Cooper",
    "Peterson", "Bailey", "Reed", "Kelly", "Howard", "Ramos", "Kim", "Cox", "Ward", "Richardson",
    "Watson", "Brooks", "Chavez", "Wood", "James", "Bennett", "Gray", "Mendoza", "Ruiz", "Hughes",
    "Price", "Alvarez", "Castillo", "Sanders", "Patel", "Myers", "Long", "Ross", "Foster", "Jimenez"
]

# Countries, items, guaranties
countries = ["United States", "Canada", "United Kingdom", "Germany", "France", "Italy", "Spain", "Netherlands", "Poland", "Australia", "Brazil", "India", "South Africa", "Mexico", "Portugal"]
items = ["Laptop 16\"", "Laptop 14\"", "Smartphone Pro", "Smartphone Lite", "USB-C Hub", "Bluetooth Headphones", "Wireless Mouse", "Portable SSD 1TB", "Mechanical Keyboard", "4K Monitor 27\"", "Smartphone"]
guaranties = ["6m", "12m", "24m", "36months", "No", "yes", "maybe", "two years", "0"]

# Generate data
data = []
for i in range(n_rows):
    # Decide if this row should be anomalous (30% chance)
    is_anomalous = random.random() < 0.3

    if is_anomalous:
        # Introduce anomalies
        anomaly_type = random.choice(['invalid_email', 'invalid_phone', 'invalid_age', 'invalid_country', 'invalid_date', 'blank_fields'])

        name = random.choice(first_names)
        soname = random.choice(last_names)
        country = random.choice(countries)
        email = f"user{i}@example.com"
        phone = f"+{random.randint(1000000000, 9999999999)}"
        age = random.randint(18, 80)
        item = random.choice(items)
        guaranty = random.choice(guaranties)
        sale_date = datetime.now() - timedelta(days=random.randint(0, 365))

        if anomaly_type == 'invalid_email':
            email = f"invalid{i}@"
        elif anomaly_type == 'invalid_phone':
            phone = f"invalid{i}"
        elif anomaly_type == 'invalid_age':
            age = random.choice([-5, 9999, "thirty"])
        elif anomaly_type == 'invalid_country':
            country = "Utopia"
        elif anomaly_type == 'invalid_date':
            sale_date = datetime.now() + timedelta(days=random.randint(1, 365))
        elif anomaly_type == 'blank_fields':
            if random.random() < 0.5:
                email = ""
            else:
                phone = ""

        # Format date
        sale_date_str = sale_date.strftime("%Y-%m-%d")

    else:
        # Valid row
        name = random.choice(first_names)
        soname = random.choice(last_names)
        country = random.choice(countries)
        email = f"user{i}@example.com"
        phone = f"+{random.randint(1000000000, 9999999999)}"
        age = random.randint(18, 80)
        item = random.choice(items)
        guaranty = random.choice(guaranties)
        sale_date_str = (datetime.now() - timedelta(days=random.randint(0, 365))).strftime("%Y-%m-%d")

    data.append({
        'name': name,
        'soname': soname,
        'country': country,
        'email': email,
        'phone': phone,
        'age': age,
        'bought_item': item,
        'guaranty': guaranty,
        'sale_date': sale_date_str
    })

# Add some duplicates for anomalous data
duplicate_indices = random.sample(range(len(data)), 20)  # 20 duplicates
for idx in duplicate_indices:
    if idx < len(data) - 1:
        data.insert(idx+1, data[idx].copy())  # Duplicate the row

# Save to CSV
with open('data/users_sales_mixed.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['name', 'soname', 'country', 'email', 'phone', 'age', 'bought_item', 'guaranty', 'sale_date']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for row in data:
        writer.writerow(row)

print(f"Generated {len(data)} rows of mixed data saved to users_sales_mixed.csv")