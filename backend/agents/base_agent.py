from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseAgent(ABC):
    def __init__(self, name: str, role: str, memory: Dict[str, Any]):
        """
        Base class for all AI agents in the game.

        :param name: Agent name (e.g., "Langley")
        :param role: Description (e.g., "Mission Handler")
        :param memory: Private memory for the agent
        """
        self.name = name
        self.role = role
        self.memory = memory 

    @abstractmethod
    def respond_to(self, input_text: str, shared_memory: Dict[str, Any]) -> str:
        """
        Respond to player's input using both shared memory and agent-specific knowledge.
        """
        pass

    def update_memory(self, key: str, value: Any) -> None:
        self.memory[key] = value

    def get_memory(self) -> Dict[str, Any]:
        return self.memory