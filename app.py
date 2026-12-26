import streamlit as st
import pandas as pd
from agent import run_agent

st.set_page_config(
    page_title="ReliefFlow",
    page_icon="🌊",
    layout="wide"
)

# Initialize project data
if "villages" not in st.session_state:
    st.session_state.villages = [
        {
            "Village": "Village A",
            "Affected People": 500,
            "Severity": "Severe",
            "Food Required": 100,
            "Medical Required": 20
        },
        {
            "Village": "Village B",
            "Affected People": 250,
            "Severity": "Moderate",
            "Food Required": 50,
            "Medical Required": 10
        },
        {
            "Village": "Village C",
            "Affected People": 400,
            "Severity": "Critical",
            "Food Required": 80,
            "Medical Required": 30
        }
    ]

if "food_stock" not in st.session_state:
    st.session_state.food_stock = 150

if "medical_stock" not in st.session_state:
    st.session_state.medical_stock = 35

if "approved_history" not in st.session_state:
    st.session_state.approved_history = []

if "ai_plan" not in st.session_state:
    st.session_state.ai_plan = None

if "ai_trace" not in st.session_state:
    st.session_state.ai_trace = []

if "ai_explanation" not in st.session_state:
    st.session_state.ai_explanation = ""

if "plan_snapshot" not in st.session_state:
    st.session_state.plan_snapshot = None


# Header
st.title("🌊 ReliefFlow")
st.subheader("AI-Powered Disaster Relief Resource Allocation")
st.write(
    "A smart platform for coordinating disaster relief resources."
)

st.divider()


# Disaster Overview
st.header("📊 Disaster Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Affected Villages",
        len(st.session_state.villages)
    )

with col2:
    st.metric(
        "Food Kits Available",
        st.session_state.food_stock
    )

with col3:
    st.metric(
        "Medical Kits Available",
        st.session_state.medical_stock
    )

st.divider()


# Resource Inventory
st.header("📦 Resource Inventory")

col1, col2 = st.columns(2)

with col1:
    food = st.number_input(
        "Available Food Kits",
        min_value=0,
        value=st.session_state.food_stock,
        step=10
    )

with col2:
    medical = st.number_input(
        "Available Medical Kits",
        min_value=0,
        value=st.session_state.medical_stock,
        step=5
    )

if st.button("Update Inventory"):
    st.session_state.food_stock = food
    st.session_state.medical_stock = medical

    st.session_state.ai_plan = None
    st.session_state.plan_snapshot = None

    st.success("Inventory updated successfully!")
    st.rerun()

st.divider()


# Add Village Requests
st.header("🏘️ Add Disaster Relief Request")

with st.form("village_form"):

    village_name = st.text_input("Village Name")

    people = st.number_input(
        "Number of Affected People",
        min_value=1,
        value=100
    )

    severity = st.selectbox(
        "Disaster Severity",
        ["Critical", "Severe", "Moderate", "Low"]
    )

    col1, col2 = st.columns(2)

    with col1:
        food_required = st.number_input(
            "Food Kits Required",
            min_value=0,
            value=20
        )

    with col2:
        medical_required = st.number_input(
            "Medical Kits Required",
            min_value=0,
            value=5
        )

    submitted = st.form_submit_button(
        "Submit Relief Request"
    )

    if submitted:
        if village_name.strip():

            st.session_state.villages.append({
                "Village": village_name.strip(),
                "Affected People": people,
                "Severity": severity,
                "Food Required": food_required,
                "Medical Required": medical_required
            })

            st.session_state.ai_plan = None
            st.session_state.plan_snapshot = None

            st.success("Relief request submitted!")
            st.rerun()

        else:
            st.error("Please enter a village name.")

st.divider()


# Display Village Requests
st.header("📋 Disaster Relief Requests")

st.dataframe(
    pd.DataFrame(st.session_state.villages),
    width="stretch",
    hide_index=True
)

st.divider()


# AI Agent Control Panel
st.header("🤖 AI Agent Control Panel")

st.write(
    "Run the relief agent to inspect requests, "
    "check inventory and prepare an allocation proposal."
)

if st.button("Run AI Agent", type="primary"):

    with st.spinner("AI agent is analysing relief requirements..."):

        plan, explanation, trace = run_agent(
            st.session_state.villages,
            st.session_state.food_stock,
            st.session_state.medical_stock
        )

    st.session_state.ai_plan = plan
    st.session_state.ai_trace = trace
    st.session_state.ai_explanation = explanation

    st.session_state.plan_snapshot = (
        st.session_state.food_stock,
        st.session_state.medical_stock,
        [v.copy() for v in st.session_state.villages]
    )

    st.rerun()


# AI Relief Agent Results
st.divider()
st.header("🤖 AI Relief Agent")

if st.session_state.ai_trace:

    st.subheader("Agent Tool Calls")

    with st.expander("View Agent Execution", expanded=True):

        for item in st.session_state.ai_trace:

            st.write(
                f"Step {item['Step']}: {item['Decision']}"
            )

            st.json(item["Result"])

            st.divider()


if st.session_state.ai_explanation:

    st.subheader("AI Agent Explanation")

    st.write(st.session_state.ai_explanation)


# AI Allocation Proposal
if st.session_state.ai_plan:

    current_snapshot = (
        st.session_state.food_stock,
        st.session_state.medical_stock,
        [v.copy() for v in st.session_state.villages]
    )

    if current_snapshot != st.session_state.plan_snapshot:

        st.warning(
            "Requests or inventory have changed. "
            "Run the AI agent again to prepare a new proposal."
        )

    else:

        plan = st.session_state.ai_plan

        st.subheader("📋 AI Agent Allocation Proposal")

        st.dataframe(
            pd.DataFrame(plan),
            width="stretch",
            hide_index=True
        )

        total_food = sum(
            item["Food Allocated"] for item in plan
        )

        total_medical = sum(
            item["Medical Allocated"] for item in plan
        )

        remaining_food = (
            st.session_state.food_stock - total_food
        )

        remaining_medical = (
            st.session_state.medical_stock - total_medical
        )

        st.subheader("📦 Projected Remaining Inventory")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Remaining Food Kits", remaining_food)

        with col2:
            st.metric("Remaining Medical Kits", remaining_medical)

        st.warning(
            "Inventory has not been deducted. "
            "Human approval is required."
        )

        if st.button("Approve Allocation Plan"):

            priority = {
                "Critical": 1,
                "Severe": 2,
                "Moderate": 3,
                "Low": 4
            }

            sorted_villages = sorted(
                st.session_state.villages,
                key=lambda v: (
                    priority.get(v["Severity"], 5),
                    -v["Affected People"]
                )
            )

            # Update village requests only after approval
            for village, result in zip(sorted_villages, plan):

                village["Food Required"] = result["Food Shortage"]
                village["Medical Required"] = result["Medical Shortage"]

            st.session_state.villages = [
                village for village in sorted_villages
                if (
                    village["Food Required"] > 0
                    or village["Medical Required"] > 0
                )
            ]

            # Deduct approved resources
            st.session_state.food_stock -= total_food
            st.session_state.medical_stock -= total_medical

            # Save approval history
            st.session_state.approved_history.extend(plan)

            # Clear previous proposal
            st.session_state.ai_plan = None
            st.session_state.ai_trace = []
            st.session_state.ai_explanation = ""
            st.session_state.plan_snapshot = None

            st.session_state.approval_success = True

            st.rerun()


# Approval Confirmation
if st.session_state.get("approval_success"):

    st.success(
        "Allocation approved! Inventory updated successfully."
    )

    st.session_state.approval_success = False


# Approved Allocation History
st.divider()
st.header("📜 Approved Allocation History")

if st.session_state.approved_history:

    st.dataframe(
        pd.DataFrame(st.session_state.approved_history),
        width="stretch",
        hide_index=True
    )

else:
    st.info("No allocations have been approved yet.")