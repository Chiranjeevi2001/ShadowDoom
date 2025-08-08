from ..agents.base_agent import BaseAgent
from ..llm_client import call_llm


class HandlerAgent(BaseAgent):
    def respond_to(self, input_text: str, shared_memory: dict) -> str:
        """
        Generate a response based on the player's input and shared game context.
        """
        mission = shared_memory.get("current_mission", "an undisclosed operation")
        location = shared_memory.get("player_location", "unknown location")

        prompt = (
            f"You are {self.name}, a seasoned mission handler.\n"
            f"Your job is to guide the player through {mission}.\n"
            f"The player is currently at {location}.\n"
            f"They just said: \"{input_text}\"\n"
            f"Respond with strategic advice or intel based on your role."
        )

        return call_llm(prompt)
