import pandas as pd
import numpy as np
from config import TRUST_INCREASE_RATE, TRUST_DECREASE_RATE


class TrustEngine:

    def __init__(self, agencies_df, transactions_df):

        self.agencies = agencies_df
        self.transactions = transactions_df


    def calculate_trust_score(self, agency_id):

        agency = self.agencies[self.agencies["agency_id"] == agency_id].iloc[0]

        base_trust = agency["trust_score"]

        agency_tx = self.transactions[self.transactions["agency_id"] == agency_id]

        fraud_tx = agency_tx[agency_tx["fraud_flag"] == 1]

        settled_tx = agency_tx[agency_tx["settled"] == 1]

        trust = base_trust

        trust += TRUST_INCREASE_RATE * len(settled_tx)

        trust -= TRUST_DECREASE_RATE * len(fraud_tx)

        trust = max(0, min(100, trust))

        return round(trust, 2)


    def recommend_trust_action(self, agency_id):

        trust = self.calculate_trust_score(agency_id)

        if trust > 80:
            return "HIGH TRUST"

        elif trust > 50:
            return "MEDIUM TRUST"

        else:
            return "LOW TRUST"