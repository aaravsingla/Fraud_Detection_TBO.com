class FinancialAgent:

    def __init__(self, credit_engine):

        self.credit_engine = credit_engine


    def analyze(self, agency_id):

        score = self.credit_engine.calculate_credit_health(agency_id)

        if score > 0.75:

            risk = "LOW"

            reason = "Strong settlement and low credit utilization"

        elif score > 0.5:

            risk = "MEDIUM"

            reason = "Moderate settlement behavior"

        else:

            risk = "HIGH"

            reason = "Poor settlement or high credit exposure"


        return {

            "agent": "Financial Agent",

            "score": score,

            "risk": risk,

            "reason": reason

        }