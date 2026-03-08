🌐 Omni-Flow AI: Multi-Agent Supply Chain Orchestrator

**Omni-Flow AI** is a TRL 3 (Experimental Proof of Concept) project built for the **AI4Dev '26 Hackathon**. It is a fully self-contained multi-agent system designed to demonstrate proactive supply chain rerouting and management using real Large Language Model (LLM) reasoning.

## 🚀 Features

- **Multi-Agent Architecture**:
  - **📦 Stock Agent**: Continuously monitors the inventory in `inventory.json` for low-stock items.
  - **🚢 Logistics Agent**: Fetches real-world context for affected physical locations (e.g., weather disruptions, port closures) using simulated real-time data.
  - **🧠 Orchestrator Agent**: Leverages the Google Gemini API to evaluate stock crises against logistics context and makes intelligent, autonomous rerouting or restocking decisions.
- **Interactive Streamlit UI**: A clean, responsive interface that displays live inventory alerts, streaming agent thought traces, and the final autonomous actions taken.
- **State Graph Workflow**: Agents communicate seamlessly through a compiled state graph using `langgraph`.

## 🛠️ Technology Stack

- **Python 3.9+**
- **[Streamlit](https://streamlit.io/)** (Frontend UI)
- **[LangGraph](https://python.langchain.com/docs/langgraph)** (Agent Orchestration & Workflow)
- **[Google Generative AI (Gemini)](https://ai.google.dev/)** (Core Reasoning Engine)
- **JSON** (Local Database Mock)

## 📦 Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/AndromedaBytes/omni-flow-ai.git
   cd omni-flow-ai
   ```

2. **Set up a Virtual Environment** (Recommended):
   ```bash
   python -m venv venv
   # On Windows
   source venv/Scripts/activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables Config**:
   Rename `.env.example` to `.env` and add your Google Gemini API key:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```

## 🎮 How to Run

1. Start the Streamlit application:
   ```bash
   streamlit run app.py
   ```
2. Open your browser and navigate to the provided local URL (usually `http://localhost:8501`).
3. Click **"🚀 Run Omni-Flow Agentic Analysis"** to see the multi-agent system in action! Notice how the UI updates in real-time as the agents think and make decisions.

## 📂 Project Structure

- `app.py`: The main Streamlit frontend application.
- `agents.py`: Contains the LangGraph configuration and the logic for the Stock, Logistics, and Orchestrator nodes.
- `inventory.json`: A mock local database containing product names, warehouses, and live inventory statuses.
- `requirements.txt`: Python package dependencies.
- `.env.example`: Template for environment variables.

---
*Built with ❤️ for E-commerce and Digital Ecosystems - AI4Dev '26 Hackathon*
