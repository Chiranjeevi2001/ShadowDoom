from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

class GameState(BaseModel):
    """
    Represents the current state of the game.
    """
    player_id: str = Field(..., description="Unique identifier for the player session")
    history: List[Dict[str, str]] = Field(default_factory=list, description="Chat history")
    current_location: str = Field(default="Unknown", description="Current location of the player")
    health: int = Field(default=100, description="Player health percentage (0-100)")
    cognitive_level: int = Field(default=100, description="Player cognitive stress level (0-100)")
    inventory: List[str] = Field(default_factory=list, description="Items carried by the player")
    mission_status: str = Field(default="Active", description="Status of the current mission")
    last_agent: str = Field(default="Narrator", description="The last agent who spoke")
    context: Dict[str, Any] = Field(default_factory=dict, description="Additional context/memory")

class PlayerInput(BaseModel):
    player_id: str
    input_text: str

class AgentResponse(BaseModel):
    agent_name: str
    response_text: str
    updated_state: Optional[Dict[str, Any]] = None
