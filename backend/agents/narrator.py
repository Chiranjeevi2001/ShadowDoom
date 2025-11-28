from .base_agent import BaseAgent
from backend.state import GameState

class NarratorAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Narrator", role="Storyteller")

    def narrate(self, state: GameState, direction: str) -> str:
        """
        Generates a narrative description based on the Game Master's direction.
        """
        prompt_template = (
            f"Narrative Direction: {direction}\n"
            "Describe the scene or action vividly. Use a thriller/noir tone.\n"
            "Keep it concise but atmospheric (max 3 sentences).\n"
        )
        return self.generate_response(state, prompt_template)
