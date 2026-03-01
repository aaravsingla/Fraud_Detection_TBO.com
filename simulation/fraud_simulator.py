import pandas as pd
import random


class FraudSimulator:


    def __init__(self, transactions_df):

        self.transactions = transactions_df


    def inject_bust_out_fraud(self, agency_id):

        new_tx = {

            "transaction_id": len(self.transactions) + 1,

            "agency_id": agency_id,

            "customer_id": random.randint(0, 200),

            "amount": random.uniform(20000, 50000),

            "fraud_flag": 1,

            "settled": 0

        }


        self.transactions.loc[len(self.transactions)] = new_tx


        return self.transactions