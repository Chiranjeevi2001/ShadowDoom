from .base_agent import BaseAgent
from backend.state import GameState
import json

class GameMasterAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="GameMaster", role="Game Logic Orchestrator")

    def determine_next_state(self, state: GameState) -> dict:
        """
        Analyzes the player's input and current state to determine the next game state updates.
        Returns a dictionary of state updates.
        """
        prompt_template = (
            "Analyze the player's input and the current game state.\n"
            "Determine the consequences of the player's actions.\n"
            "Occasionally (20% chance) introduce a 'Random Event' (e.g., sudden noise, system glitch, minor injury) even if the player's action didn't explicitly cause it.\n"
            "Output ONLY a JSON object with the following keys:\n"
            "- 'mission_status': Update if changed\n"
            "- 'current_location': Update if moved\n"
            "- 'health_change': Integer value to add/subtract from health (e.g., -10, +5, 0)\n"
            "- 'cognitive_change': Integer value to add/subtract from cognitive level (e.g., -5, +10, 0)\n"
            "- 'inventory_updates': List of items to add/remove\n"
            "- 'narrative_direction': Instruction for the Narrator. If a Random Event occurs, explicitly mention it here.\n"
            "- 'next_agent': 'Narrator' or 'Handler'\n"
        )
        
        response = self.generate_response(state, prompt_template)
        
        try:
            # Clean up potential markdown formatting from LLM
            cleaned_response = response.replace("```json", "").replace("```", "").strip()
            updates = json.loads(cleaned_response)
            return updates
        except json.JSONDecodeError:
            print(f"Error decoding GameMaster response: {response}")
            return {"next_agent": "Narrator", "narrative_direction": "The game master is confused. Continue the story naturally."}
