class NetworkAgent:

    def __init__(self, identity_engine):

        self.identity_engine = identity_engine


    def analyze(self, agency_id):

        identity = self.identity_engine.calculate_identity_integrity(agency_id)

        if identity > 0.8:

            risk = "LOW"

            reason = "Clean network and customer profile"

        elif identity > 0.6:

            risk = "MEDIUM"

            reason = "Some suspicious associations"

        else:

            risk = "HIGH"

            reason = "High fraud-linked network activity"


        return {

            "agent": "Network Agent",

            "score": identity,

            "risk": risk,

            "reason": reason

        }