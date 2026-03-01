class DecisionEngine:

    def make_decision(self, agent_results, critic_result):

        risk_levels = [result["risk"] for result in agent_results]

        high_risk = risk_levels.count("HIGH")

        medium_risk = risk_levels.count("MEDIUM")


        if critic_result["decision"] == "CRITIC ALERT":

            return "FREEZE"

        elif high_risk >= 2:

            return "REDUCE CREDIT"

        elif medium_risk >= 2:

            return "VERIFY"

        else:

            return "APPROVE"