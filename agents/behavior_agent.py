class BehaviorAgent:

    def __init__(self, trust_engine):

        self.trust_engine = trust_engine


    def analyze(self, agency_id):

        trust = self.trust_engine.calculate_trust_score(agency_id)

        if trust > 80:

            risk = "LOW"

            reason = "Consistent trustworthy behavior"

        elif trust > 50:

            risk = "MEDIUM"

            reason = "Moderate trust"

        else:

            risk = "HIGH"

            reason = "Low trust and risky behavior"


        return {

            "agent": "Behavior Agent",

            "score": trust,

            "risk": risk,

            "reason": reason

        }