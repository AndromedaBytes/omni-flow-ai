import streamlit as st
import json
import time
import os
import agents
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Omni-Flow AI", page_icon="🌐", layout="wide")

# Custom CSS for a better UI look
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        font-size: 18px;
        font-weight: bold;
        padding: 15px;
        border-radius: 8px;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌐 Omni-Flow AI: Multi-Agent Supply Chain Orchestrator")
st.markdown("**(E-commerce and Digital Ecosystems - AI4Dev '26 Hackathon)**")

# Sidebar for Inventory
with st.sidebar:
    st.header("📊 Live Inventory Status")
    try:
        with open("inventory.json", "r") as f:
            inventory = json.load(f)
            
        for item in inventory:
            stock = item.get("inventory", 0)
            if stock < 10:
                st.error(f"**{item['name']}**\n\nStock: {stock} Units (Location: {item['warehouse']})")
            else:
                st.success(f"**{item['name']}**\n\nStock: {stock} Units (Location: {item['warehouse']})")
    except FileNotFoundError:
        st.warning("⚠️ `inventory.json` not found in current directory.")

st.markdown("---")

run_button = st.button("🚀 Run Omni-Flow Agentic Analysis")

if run_button:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_key_here":
        st.warning("⚠️ `GEMINI_API_KEY` is not set or using default value. The Orchestrator will fail to call Gemini. Please set it in `.env`.")

    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🤖 Agent Thought Trace")
        trace_container = st.container()
        
    with col2:
        st.subheader("⚡ Autonomous Action Taken")
        action_container = st.empty()
        action_container.info("Awaiting orchestrator decision...")

    full_logs = []
    
    # Run the graph and stream events
    for step_event in agents.run_omni_flow():
        for node_name, state_update in step_event.items():
            new_logs = state_update.get("logs", [])
            added_logs = new_logs[len(full_logs):]
            
            if added_logs:
                with col1:
                    with st.spinner(f"{node_name.replace('_', ' ')} is active..."):
                        time.sleep(1.5)  # Make it visually impactful for the demo
                        for log_line in added_logs:
                            st.markdown(f"> {log_line}")
                full_logs.extend(added_logs)
            
            if node_name == "Orchestrator_Agent" and state_update.get("final_decision"):
                with col2:
                    action_container.empty()
                    with st.container():
                        st.success("Analysis Complete & Rerouting Executed!")
                        st.markdown(state_update.get("final_decision"))

    st.balloons()
