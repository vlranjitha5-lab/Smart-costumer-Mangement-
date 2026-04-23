from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

fake = Faker()

# Options
regions = ["North America", "Europe", "Asia", "South America", "Africa"]
plan_tiers = ["Basic", "Standard", "Premium", "Enterprise"]
devices = ["Laptop", "Mobile", "Tablet", "Desktop"]

def random_date(start_days=365):
    return fake.date_between(start_date=f'-{start_days}d', end_date='today')

def generate_device_inventory():
    inventory = {}
    for device in devices:
        inventory[device] = random.randint(0, 50)
    return inventory

def generate_support_tickets():
    tickets = []
    for _ in range(random.randint(1, 5)):
        tickets.append({
            "ticket_id": fake.uuid4(),
            "issue": fake.sentence(nb_words=6),
            "status": random.choice(["Open", "Closed", "In Progress"]),
            "resolution_time_days": random.randint(1, 10)
        })
    return tickets

def generate_usage_metrics():
    return {
        "monthly_logins": random.randint(10, 500),
        "api_calls": random.randint(1000, 100000),
        "storage_used_gb": round(random.uniform(1, 500), 2)
    }

data = []

for i in range(220):  # 200+ records
    start_date = random_date(1000)
    end_date = start_date + timedelta(days=random.randint(180, 730))

    record = {
        "customer_id": fake.uuid4(),
        "company_name": fake.company(),
        "region": random.choice(regions),
        "plan_tier": random.choice(plan_tiers),
        "contract_start": start_date,
        "contract_end": end_date,
        "device_inventory": generate_device_inventory(),
        "support_tickets": generate_support_tickets(),
        "nps_score": random.randint(-100, 100),
        "usage_metrics": generate_usage_metrics()
    }

    data.append(record)

# Convert to DataFrame
df = pd.DataFrame(data)

# Save files
df.to_csv("synthetic_customers.csv", index=False)
df.to_json("synthetic_customers.json", orient="records", indent=2)

print("✅ Data generated successfully!")
print("Files created: synthetic_customers.csv & synthetic_customers.json")