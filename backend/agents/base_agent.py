from typing import Dict, Any, List
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_cohere import ChatCohere
from langchain_core.prompts import ChatPromptTemplate
from backend.state import GameState

class BaseAgent:
    def __init__(self, name: str, role: str, model_name: str = "command-a-03-2025"):
        self.name = name
        self.role = role
        self.llm = ChatCohere(model=model_name, temperature=0.7)

    def generate_response(self, state: GameState, prompt_template: str) -> str:
        """
        Generates a response based on the current state and a specific prompt template.
        """
        system_prompt = (
            f"You are {self.name}, a {self.role} in a spy thriller game.\n"
            f"Your goal is to immerse the player in the narrative.\n"
            f"Do not break character. Do not mention you are an AI.\n"
            f"Current Location: {state.current_location}\n"
            f"Inventory: {', '.join(state.inventory)}\n"
            f"Mission Status: {state.mission_status}\n"
        )

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("system", prompt_template),
            ("human", "{input_text}")
        ])

        chain = prompt | self.llm
        
        # Get the last player input
        last_input = state.history[-1]['content'] if state.history and state.history[-1]['role'] == 'user' else ""

        response = chain.invoke({"input_text": last_input})
        return response.content