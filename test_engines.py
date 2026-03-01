import pandas as pd

from engines.credit_engine import CreditEngine
from engines.identity_engine import IdentityEngine
from engines.trust_engine import TrustEngine


agencies = pd.read_csv("data/agencies.csv")
transactions = pd.read_csv("data/transactions.csv")
customers = pd.read_csv("data/customers.csv")


agency_id = 0


credit_engine = CreditEngine(agencies, transactions)

identity_engine = IdentityEngine(agencies, transactions, customers)

trust_engine = TrustEngine(agencies, transactions)


print("Credit Health:", credit_engine.calculate_credit_health(agency_id))

print("Credit Action:", credit_engine.recommend_credit_action(agency_id))


print("Identity Score:", identity_engine.calculate_identity_integrity(agency_id))

print("Identity Action:", identity_engine.recommend_identity_action(agency_id))


print("Trust Score:", trust_engine.calculate_trust_score(agency_id))

print("Trust Action:", trust_engine.recommend_trust_action(agency_id))