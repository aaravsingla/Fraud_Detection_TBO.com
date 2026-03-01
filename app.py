import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Engines
from engines.credit_engine import CreditEngine
from engines.identity_engine import IdentityEngine
from engines.trust_engine import TrustEngine

# Agents
from agents.financial_agent import FinancialAgent
from agents.behavior_agent import BehaviorAgent
from agents.network_agent import NetworkAgent
from agents.counterparty_agent import CounterpartyAgent
from agents.critic_agent import CriticAgent

# Decision
from decision.decision_engine import DecisionEngine

# Simulator
from simulation.fraud_simulator import FraudSimulator


# ---------------------------
# PAGE CONFIG
# ---------------------------

st.set_page_config(
    page_title="Agentic AI Fraud Intelligence System",
    layout="wide"
)

st.title("Adaptive Dual-State Agentic Fraud Intelligence System")


# ---------------------------
# LOAD DATA
# ---------------------------

@st.cache_data
def load_data():

    agencies = pd.read_csv("data/agencies.csv")
    transactions = pd.read_csv("data/transactions.csv")
    customers = pd.read_csv("data/customers.csv")

    return agencies, transactions, customers


agencies, transactions, customers = load_data()


# ---------------------------
# SESSION STATE FOR LIVE FRAUD SIMULATION
# ---------------------------

if "transactions_live" not in st.session_state:

    st.session_state.transactions_live = transactions.copy()


transactions = st.session_state.transactions_live


# ---------------------------
# SELECT AGENCY
# ---------------------------

agency_id = st.selectbox(

    "Select Agency ID",

    agencies["agency_id"].values

)


# ---------------------------
# INITIALIZE ENGINES
# ---------------------------

credit_engine = CreditEngine(agencies, transactions)

identity_engine = IdentityEngine(agencies, transactions, customers)

trust_engine = TrustEngine(agencies, transactions)


# ---------------------------
# INITIALIZE AGENTS
# ---------------------------

financial = FinancialAgent(credit_engine)

behavior = BehaviorAgent(trust_engine)

network = NetworkAgent(identity_engine)

counterparty = CounterpartyAgent(transactions, customers)

critic = CriticAgent()

decision_engine = DecisionEngine()


# ---------------------------
# CALCULATE SCORES
# ---------------------------

credit_score = credit_engine.calculate_credit_health(agency_id)

identity_score = identity_engine.calculate_identity_integrity(agency_id)

trust_score = trust_engine.calculate_trust_score(agency_id)


# ---------------------------
# DISPLAY SCORES
# ---------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Credit Health", credit_score)

col2.metric("Identity Integrity", identity_score)

col3.metric("Trust Score", trust_score)


# ---------------------------
# RUN AGENTS
# ---------------------------

results = [

    financial.analyze(agency_id),

    behavior.analyze(agency_id),

    network.analyze(agency_id),

    counterparty.analyze(agency_id)

]


critic_result = critic.analyze(results)

decision = decision_engine.make_decision(results, critic_result)


# ---------------------------
# SHOW AGENT REASONING
# ---------------------------

st.header("Agent Reasoning")

for r in results:

    st.write(

        f"{r['agent']} → Risk: {r['risk']} → Reason: {r['reason']}"

    )


# ---------------------------
# CRITIC AGENT
# ---------------------------

st.header("Critic Agent")

st.write(

    f"{critic_result['decision']} → {critic_result['reason']}"

)


# ---------------------------
# FINAL DECISION DISPLAY
# ---------------------------

st.header("Final Decision")

if decision == "APPROVE":

    st.success("APPROVE")

elif decision == "VERIFY":

    st.warning("VERIFY")

elif decision == "REDUCE CREDIT":

    st.warning("REDUCE CREDIT")

else:

    st.error("FREEZE ACCOUNT")


# ---------------------------
# CREDIT GAUGE
# ---------------------------

st.header("Credit Health Gauge")

fig = go.Figure(

    go.Indicator(

        mode="gauge+number",

        value=credit_score,

        gauge={

            "axis": {"range": [0, 1]},

            "bar": {"color": "darkblue"}

        }

    )

)

st.plotly_chart(fig, use_container_width=True)


# ---------------------------
# FRAUD SIMULATION
# ---------------------------

st.header("Fraud Simulation")

simulator = FraudSimulator(transactions)


if st.button("Simulate Bust-Out Fraud"):

    st.session_state.transactions_live = simulator.inject_bust_out_fraud(agency_id)

    st.error("Bust-Out Fraud Injected! System Re-Evaluating...")


# ---------------------------
# RESET BUTTON
# ---------------------------

if st.button("Reset Simulation"):

    st.session_state.transactions_live = load_data()[1]

    st.success("Simulation Reset Complete")