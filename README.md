# ReliefFlow-AI Agent for disaster Relief Resource Allocation
##Live Demo: [Open ReliefFlow](https://reliefflow-hu3x9xtarp2xaahgexe43z.streamlit.app/)

## 📌 About the Project
ReliefFlow is an AI agent-based disaster relief resource allocation system designed to simplify the management and distribution of essential resources during emergencies.

It provides a centralized dashboard to manage disaster requests, monitor available inventory, prioritize affected villages and generate resource allocation proposals based on disaster severity and resource availability.
## 🎯 Key Features

- *Disaster Overview:* Displays affected villages, people and available resources.
- *Inventory Management:* Tracks available food and medical supplies.
- *Request Management:* Allows users to add disaster relief requests.
- *AI Agent-Based Allocation:* Analyses requests, prioritizes villages and generates allocation proposals.
- *Shortage Analysis:* Identifies unmet resource requirements.
- *Human Approval:* Requires approval before updating inventory.
- *Allocation History:* Maintains records of approved plans.

## 🤖 AI Agent Functionality

ReliefFlow uses a goal-directed, rule-based AI agent implemented in Python.

The agent:
1. Observes village requests and available inventory.
2. Analyses disaster severity and affected population.
3. Selects and executes tools to process the information.
4. Generates a resource allocation proposal.
5. Analyses remaining shortages and provides an execution trace.

Human approval is required before the proposed allocation is applied.

## 🛠️ Technology Stack

- Python
- Streamlit
- Pandas

## 📂 Project Structure

text
ReliefFlow/
├── app.py
├── agent.py
├── requirements.txt
├── .gitignore
└── README.md


## ⚙️ Run Locally

Clone the repository:

bash
git clone YOUR_GITHUB_REPOSITORY_URL


Install dependencies:

bash
pip install -r requirements.txt


Run the application:

bash
streamlit run app.py


## 🚀 Future Enhancements
- Real-time disaster information integration.
- Advanced resource allocation optimization.
- Geographical visualization of affected areas.
- Support for additional relief resources.


- Real-time disaster in

