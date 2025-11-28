from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
from .state import GameState
from .agents.game_master import GameMasterAgent
from .agents.narrator import NarratorAgent

# Initialize Agents
game_master = GameMasterAgent()
narrator = NarratorAgent()

def input_node(state: GameState):
    # This node just passes the state through, logic handled in GameMaster
    return state

def game_master_node(state: GameState):
    updates = game_master.determine_next_state(state)
    
    # Apply updates to state
    new_state = state.copy()
    if "current_location" in updates:
        new_state.current_location = updates["current_location"]
    if "mission_status" in updates:
        new_state.mission_status = updates["mission_status"]
    
    # Apply stat changes
    health_change = updates.get("health_change", 0)
    cognitive_change = updates.get("cognitive_change", 0)
    
    new_state.health = max(0, min(100, new_state.health + health_change))
    new_state.cognitive_level = max(0, min(100, new_state.cognitive_level + cognitive_change))
    
    # Store internal logic for the next node
    new_state.context["narrative_direction"] = updates.get("narrative_direction", "Continue story")
    new_state.context["next_agent"] = updates.get("next_agent", "Narrator")
    
    return new_state

def narrator_node(state: GameState):
    direction = state.context.get("narrative_direction", "")
    response = narrator.narrate(state, direction)
    
    # Update history
    new_history = state.history + [{"role": "assistant", "content": response}]
    state.history = new_history
    state.last_agent = "Narrator"
    
    return {"history": new_history, "last_agent": "Narrator"}

# Define the graph
workflow = StateGraph(GameState)

workflow.add_node("game_master", game_master_node)
workflow.add_node("narrator", narrator_node)

workflow.set_entry_point("game_master")

workflow.add_edge("game_master", "narrator")
workflow.add_edge("narrator", END)

app = workflow.compile()
