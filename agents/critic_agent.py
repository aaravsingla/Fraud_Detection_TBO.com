class CriticAgent:

    def analyze(self, agent_results):

        high_risk_count = sum(
            1 for result in agent_results if result["risk"] == "HIGH"
        )

        if high_risk_count >= 2:

            decision = "CRITIC ALERT"

            reason = "Multiple agents detect high risk"

        elif high_risk_count == 1:

            decision = "CRITIC WARNING"

            reason = "Some risk signals detected"

        else:

            decision = "CRITIC SAFE"

            reason = "No major risk signals"


        return {

            "agent": "Critic Agent",

            "decision": decision,

            "reason": reason

        }