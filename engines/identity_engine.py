import pandas as pd
import numpy as np
from config import IDENTITY_RISK_THRESHOLD


class IdentityEngine:

    def __init__(self, agencies_df, transactions_df, customers_df):

        self.agencies = agencies_df
        self.transactions = transactions_df
        self.customers = customers_df


    def calculate_identity_integrity(self, agency_id):

        agency_tx = self.transactions[self.transactions["agency_id"] == agency_id]

        fraud_tx = agency_tx[agency_tx["fraud_flag"] == 1]

        fraud_ratio = len(fraud_tx) / (len(agency_tx) + 1)

        customer_ids = agency_tx["customer_id"]

        customer_risks = self.customers[
            self.customers["customer_id"].isin(customer_ids)
        ]["risk_score"]

        avg_customer_risk = customer_risks.mean() if len(customer_risks) > 0 else 0.5

        identity_score = (
            0.6 * (1 - fraud_ratio)
            + 0.4 * (1 - avg_customer_risk)
        )

        return round(identity_score, 2)


    def recommend_identity_action(self, agency_id):

        score = self.calculate_identity_integrity(agency_id)

        if score > 0.8:
            return "IDENTITY SAFE"

        elif score > IDENTITY_RISK_THRESHOLD:
            return "VERIFY IDENTITY"

        else:
            return "HIGH FRAUD RISK"