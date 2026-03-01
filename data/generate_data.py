import pandas as pd
import numpy as np
from faker import Faker
import random
import os

fake = Faker()

DATA_PATH = "data/"

def generate_agencies(n=50):

    agencies = []

    for i in range(n):

        agencies.append({

            "agency_id": i,

            "agency_name": fake.company(),

            "trust_score": random.uniform(40, 80),

            "credit_limit": random.uniform(20000, 100000),

            "used_credit": random.uniform(0, 20000),

            "settlement_ratio": random.uniform(0.6, 1.0),

            "chargeback_ratio": random.uniform(0.0, 0.2),

            "fraud_flag": random.choice([0, 1])

        })

    return pd.DataFrame(agencies)


def generate_customers(n=200):

    customers = []

    for i in range(n):

        customers.append({

            "customer_id": i,

            "customer_name": fake.name(),

            "risk_score": random.uniform(0, 1)

        })

    return pd.DataFrame(customers)


def generate_transactions(agencies, customers, n=1000):

    transactions = []

    for i in range(n):

        agency = agencies.sample(1).iloc[0]

        customer = customers.sample(1).iloc[0]

        amount = random.uniform(500, 10000)

        fraud = 1 if random.random() < 0.1 else 0

        transactions.append({

            "transaction_id": i,

            "agency_id": agency["agency_id"],

            "customer_id": customer["customer_id"],

            "amount": amount,

            "fraud_flag": fraud,

            "settled": random.choice([0, 1])

        })

    return pd.DataFrame(transactions)


def save_all():

    if not os.path.exists(DATA_PATH):

        os.makedirs(DATA_PATH)

    agencies = generate_agencies()

    customers = generate_customers()

    transactions = generate_transactions(agencies, customers)

    agencies.to_csv(DATA_PATH + "agencies.csv", index=False)

    customers.to_csv(DATA_PATH + "customers.csv", index=False)

    transactions.to_csv(DATA_PATH + "transactions.csv", index=False)

    print("Data generated successfully.")


if __name__ == "__main__":

    save_all()