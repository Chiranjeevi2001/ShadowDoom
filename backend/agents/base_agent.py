from abc import ABC, abstractmethod
from typing import Dict, Any
from ..llm_client import call_llm
import json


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
        # self.memory = memory
        self.memory = memory or {}
        self.initialized = False 
        
    def initialize_persona(self, world_context: str) -> None:
        """
        Initializes agent's persona using LLM and stores it in memory.
        """
        prompt = (
            f"You are a highly specialized AI role-playing game generator. Your sole function is to create a character description for a spy thriller in a strict JSON format. Do not output any text, explanation, or markdown formatting outside of the single, valid JSON object.\n\n"
            f"The character's name is '{self.name}' and their role is '{self.role}'.\n"
            f"The world context is: {world_context}\n\n"
            f"Adhere to the following JSON schema and instructions precisely.\n\n"
            f"**JSON Schema:**\n"
            f"{{\n"
            f'  "backstory": "A detailed and compelling narrative of the character\'s past. This must include their recruitment into espionage, a summary of a pivotal past mission that shaped them, and their core personal motivation or inner conflict. This should be a minimum of three sentences.",\n'
            f'  "speaking_style": "A concise description of the character\'s typical manner of speaking. This should include their tone, pacing, vocabulary, and any distinctive verbal habits or accents. This should be two to three sentences.",\n'
            f'  "special_knowledge": "A specific and unique area of expertise relevant to espionage. Avoid generic skills. This should detail a niche field such as \'Forensic analysis of digital architecture for tracking shadow financial networks\' or \'Expertise in Cold War-era dead drop techniques and microdot photography\'. This should be a single, detailed sentence."\n'
            f"}}\n\n"
            f"---\n"
            f"**Example 1:**\n"
            f"{{\n"
            f"  \"backstory\": \"Dr. Aris Thorne was a celebrated antiquarian and historian at the University of Oxford before a devastating discovery. While authenticating a set of ancient manuscripts, he uncovered a hidden cipher that detailed a planned assassination by a shadowy cabal known as the Argent Hand. After MI6 dismissed his findings, he took matters into his own hands, using his historical knowledge to thwart the plot, which led to his reluctant recruitment as a field consultant. He is now driven by the conviction that history\'s forgotten secrets are the key to preventing future catastrophes.\",\n"
            f"  \"speaking_style\": \"Aris speaks with the deliberate, articulate precision of a lifelong academic. His tone is often didactic, and he has a habit of contextualizing current events with historical analogies. In moments of stress, his speech becomes more clipped and he defaults to citing obscure historical quotes.\",\n"
            f" \"special_knowledge\": \"Possesses an unparalleled expertise in symbology and ancient cryptography, allowing him to decipher codes and recognize patterns in historical artifacts that others would overlook.\"\n"
            f"}}\n\n"
            f"---\n"
            f"**Example 2:**\n"
            f"{{\n"
            f"  \"backstory\": \"Known in the underworld only as \'Nightingale\', she was once a rising star in the Mossad, specializing in honey trap and infiltration operations. During a mission in Dubai to compromise a weapons financier, her cover was blown, and she was disavowed and left for dead by her own agency. She survived and now operates as a freelance intelligence operative, selling her skills to the highest bidder, motivated by a burning desire for revenge against her former handler and the system that betrayed her.\",\n"
            f"  \"speaking_style\": \"Her voice is a carefully controlled instrument, typically low and melodic, capable of feigning intimacy and disarming targets with ease. She is a verbal chameleon, seamlessly adopting regional accents and slang. However, her true speaking style is laced with cynical, biting sarcasm.\",\n"
            f"  \"special_knowledge\": \"Mastery of psychological manipulation and social engineering, including the practical application of micro-expressions and neuro-linguistic programming to extract information and influence behavior.\"\n"
            f"}}\n\n"
            f"---\n"
            f"**Example 3:**\n"
            f"{{\n"
            f" \"backstory\": \"Mikhail \'The Architect\' Volkov was a former FSB engineer, the brilliant mind behind Russia\'s most secure government data fortresses. After his family was threatened by a corrupt superior officer seeking to sell state secrets, Mikhail faked his own death and escaped to the West. He now works in the shadows, using his intimate knowledge of state-level digital infrastructure to protect dissidents and expose corruption. He is perpetually haunted by the fear that his past will catch up to him and endanger the new life he has tried to build.\",\n"
            f"  \"speaking_style\": \"Mikhail is a man of extreme economy in his speech, often communicating in blunt, technical, and declarative statements. He speaks with a thick Russian accent and avoids small talk, preferring to let his actions and the data speak for themselves. His tone is consistently flat and devoid of emotion, a habit learned from years of high-stakes, high-pressure work.\",\n"
            f"  \"special_knowledge\": \"Expert-level knowledge in designing and defeating secure digital and physical infrastructures, including everything from encrypted networks and server architecture to an understanding of the structural weaknesses in hardened government bunkers.\"\n"
            f"}}\n\n"
            f"---\n"
            f"**Generate the JSON for the specified character below. Output only the JSON object.**\n"
        )

        raw_output = call_llm(prompt)
        
        try:
            persona_data = json.loads(raw_output)
            self.memory["backstory"] = persona_data.get("backstory", "")
            self.memory["speaking_style"] = persona_data.get("speaking_style", "")
            self.memory["special_knowledge"] = persona_data.get("special_knowledge", "")
            self.initialized = True
        except json.JSONDecodeError:
            # If LLM response wasn't valid JSON, store it raw
            self.memory["persona_raw"] = raw_output
            self.initialized = True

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