import sys
import os
from dotenv import load_dotenv

load_dotenv()

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from backend.state import GameState
from backend.graph import app as game_graph

def test_game_flow():
    print("Initializing Game State...")
    state = GameState(
        player_id="test-player",
        current_location="Safe House",
        mission_status="Briefing Pending",
        history=[{"role": "assistant", "content": "Welcome, Agent."}]
    )

    print("\n--- Turn 1: Player Input ---")
    user_input = "I want to check the dossier on the table."
    print(f"User: {user_input}")
    
    state.history.append({"role": "user", "content": user_input})
    
    print("Running Graph...")
    try:
        final_state = game_graph.invoke(state)
        print("\n--- Response ---")
        print(f"Agent: {final_state['history'][-1]['content']}")
        print(f"Location: {final_state.get('current_location')}")
        print(f"Mission: {final_state.get('mission_status')}")
        print("\n[SUCCESS] Game flow verified.")
    except Exception as e:
        print(f"\n[ERROR] Graph execution failed: {e}")

if __name__ == "__main__":
    test_game_flow()
