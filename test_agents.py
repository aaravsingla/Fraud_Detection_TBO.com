import pandas as pd

from engines.credit_engine import CreditEngine
from engines.identity_engine import IdentityEngine
from engines.trust_engine import TrustEngine

from agents.financial_agent import FinancialAgent
from agents.behavior_agent import BehaviorAgent
from agents.network_agent import NetworkAgent
from agents.counterparty_agent import CounterpartyAgent
from agents.critic_agent import CriticAgent

from decision.decision_engine import DecisionEngine


agencies = pd.read_csv("data/agencies.csv")
transactions = pd.read_csv("data/transactions.csv")
customers = pd.read_csv("data/customers.csv")


agency_id = 0


credit_engine = CreditEngine(agencies, transactions)
identity_engine = IdentityEngine(agencies, transactions, customers)
trust_engine = TrustEngine(agencies, transactions)


financial = FinancialAgent(credit_engine)
behavior = BehaviorAgent(trust_engine)
network = NetworkAgent(identity_engine)
counterparty = CounterpartyAgent(transactions, customers)


results = [

    financial.analyze(agency_id),

    behavior.analyze(agency_id),

    network.analyze(agency_id),

    counterparty.analyze(agency_id)

]


critic = CriticAgent()

critic_result = critic.analyze(results)


decision_engine = DecisionEngine()

decision = decision_engine.make_decision(results, critic_result)


print("\nAgent Results:\n")

for r in results:

    print(r)


print("\nCritic Result:\n")

print(critic_result)


print("\nFINAL DECISION:\n")

print(decision)