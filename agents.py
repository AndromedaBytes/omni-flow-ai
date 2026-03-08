import json
import os
from typing import TypedDict, Optional, Annotated
from dotenv import load_dotenv
import google.generativeai as genai
from langgraph.graph import StateGraph, START, END

# Load environment variables
load_dotenv()

# We expect the API key to be set in environment variables
api_key = os.getenv("GEMINI_API_KEY")
if api_key and api_key != "your_key_here":
    genai.configure(api_key=api_key)

class AgentState(TypedDict):
    inventory_alerts: list[dict]
    logistics_context: Optional[str]
    final_decision: Optional[str]
    logs: list[str]

def stock_node(state: AgentState):
    logs = list(state.get("logs", []))
    logs.append("📦 **Stock Agent**: Checking `inventory.json` for low stock items...")
    
    try:
        with open("inventory.json", "r") as f:
            inventory = json.load(f)
    except FileNotFoundError:
        logs.append("❌ **Stock Agent**: `inventory.json` not found!")
        return {"inventory_alerts": [], "logs": logs}
    
    alerts = []
    for item in inventory:
        if item.get("inventory", 0) < 10:
            alerts.append(item)
            logs.append(f"⚠️ **Stock Agent**: Alert! {item['name']} in {item['warehouse']} is LOW ({item['inventory']} units).")
            
    if not alerts:
        logs.append("✅ **Stock Agent**: All stock levels are healthy.")
        
    return {"inventory_alerts": alerts, "logs": logs}

def logistics_node(state: AgentState):
    alerts = state.get("inventory_alerts", [])
    logs = list(state.get("logs", []))
    
    if not alerts:
        return {"logistics_context": None, "logs": logs}
        
    logs.append("🚢 **Logistics Agent**: Fetching real-world context for affected locations...")
    
    # Simulating a RAG / Web Search lookup based on the specific location
    affected_locations = [item.get("warehouse", "") for item in alerts]
    
    context = ""
    if any("Chennai" in loc for loc in affected_locations):
        context = "Heavy cyclone warning in the Bay of Bengal. Chennai Port operations suspended for 48 hours. Flights from Chennai are delayed, but road transport to Bangalore is open."
        logs.append("🚨 **Logistics Agent**: Critical weather event detected affecting Chennai operations! Port suspended.")
    else:
        context = "All logistics operations normal."
        logs.append("✅ **Logistics Agent**: No severe disruptions in logistics networks.")
        
    return {"logistics_context": context, "logs": logs}

def orchestrator_node(state: AgentState):
    alerts = state.get("inventory_alerts", [])
    context = state.get("logistics_context")
    logs = list(state.get("logs", []))
    
    if not alerts:
        logs.append("🧠 **Orchestrator Agent**: No alerts to process.")
        return {"final_decision": "No action required. Stock levels normal.", "logs": logs}
        
    logs.append("🧠 **Orchestrator Agent**: Contacting Gemini API to evaluate stock crisis and logistics context...")
    
    prompt = f"""
You are an expert Supply Chain Orchestrator Agent. Your job is to resolve critical supply chain disruptions proactively.

CURRENT PROBLEM:
We have low stock items: {json.dumps(alerts, indent=2)}

REAL-TIME LOGISTICS CONTEXT:
{context}

INSTRUCTIONS:
Provide a detailed, reasoned decision on how to reroute or solve this issue. 
1. Acknowledge the problem and the constraints.
2. Propose a specific, concrete rerouting or restocking plan (e.g., source from a different warehouse or change transport mode).
3. Include estimated time saved and estimated relative cost impact.
Format your response in professional markdown. Keep it concise but authoritative.
"""
    
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        decision = response.text
        logs.append("✅ **Orchestrator Agent**: Gemini has generated an optimal resolution plan.")
    except Exception as e:
        decision = f"**Error calling Gemini API**: `{str(e)}`\n\nPlease check if `GEMINI_API_KEY` is correctly set in `.env`."
        logs.append("❌ **Orchestrator Agent**: Failed to reach Gemini API.")
        
    return {"final_decision": decision, "logs": logs}

def create_graph():
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("Stock_Agent", stock_node)
    workflow.add_node("Logistics_Agent", logistics_node)
    workflow.add_node("Orchestrator_Agent", orchestrator_node)
    
    # Add edges
    workflow.add_edge(START, "Stock_Agent")
    workflow.add_edge("Stock_Agent", "Logistics_Agent")
    workflow.add_edge("Logistics_Agent", "Orchestrator_Agent")
    workflow.add_edge("Orchestrator_Agent", END)
    
    return workflow.compile()

def run_omni_flow():
    app = create_graph()
    initial_state = {"inventory_alerts": [], "logistics_context": None, "final_decision": None, "logs": []}
    
    # We yield intermediate steps so the UI can show progress.
    for event in app.stream(initial_state):
        yield event
