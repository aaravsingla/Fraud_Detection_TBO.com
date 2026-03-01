import pandas as pd
import numpy as np
from config import CREDIT_HEALTH_THRESHOLD


class CreditEngine:

    def __init__(self, agencies_df, transactions_df):

        self.agencies = agencies_df
        self.transactions = transactions_df


    def calculate_exposure(self, agency_id):

        agency_tx = self.transactions[self.transactions["agency_id"] == agency_id]

        unsettled = agency_tx[agency_tx["settled"] == 0]["amount"].sum()

        settled = agency_tx[agency_tx["settled"] == 1]["amount"].sum()

        return unsettled, settled


    def calculate_credit_health(self, agency_id):

        agency = self.agencies[self.agencies["agency_id"] == agency_id].iloc[0]

        unsettled, settled = self.calculate_exposure(agency_id)

        total = unsettled + settled + 1

        settlement_ratio = settled / total

        chargeback_ratio = agency["chargeback_ratio"]

        credit_utilization = agency["used_credit"] / (agency["credit_limit"] + 1)

        score = (
            0.5 * settlement_ratio
            + 0.3 * (1 - chargeback_ratio)
            + 0.2 * (1 - credit_utilization)
        )

        return round(score, 2)


    def recommend_credit_action(self, agency_id):

        health = self.calculate_credit_health(agency_id)

        if health > 0.75:
            return "EXPAND CREDIT"

        elif health > CREDIT_HEALTH_THRESHOLD:
            return "MAINTAIN CREDIT"

        elif health > 0.3:
            return "REDUCE CREDIT"

        else:
            return "FREEZE CREDIT"