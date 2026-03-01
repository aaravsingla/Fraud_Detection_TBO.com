import pandas as pd


class CounterpartyAgent:

    def __init__(self, transactions_df, customers_df):

        self.transactions = transactions_df

        self.customers = customers_df


    def analyze(self, agency_id):

        tx = self.transactions[self.transactions["agency_id"] == agency_id]

        customer_ids = tx["customer_id"]

        risk_scores = self.customers[
            self.customers["customer_id"].isin(customer_ids)
        ]["risk_score"]

        avg_risk = risk_scores.mean() if len(risk_scores) > 0 else 0.5


        if avg_risk < 0.3:

            risk = "LOW"

            reason = "Safe customer base"

        elif avg_risk < 0.6:

            risk = "MEDIUM"

            reason = "Moderate customer risk"

        else:

            risk = "HIGH"

            reason = "High-risk customer associations"


        return {

            "agent": "Counterparty Agent",

            "score": avg_risk,

            "risk": risk,

            "reason": reason

        }