from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .state import GameState, PlayerInput
from .graph import app as game_graph
import uuid

app = FastAPI(title="ShadowDoom API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for game states (replace with DB in production)
games = {}

class StartGameResponse(BaseModel):
    player_id: str
    message: str

@app.post("/game/start", response_model=StartGameResponse)
async def start_game():
    player_id = str(uuid.uuid4())
    initial_state = GameState(
        player_id=player_id,
        current_location="Safe House",
        mission_status="Briefing Pending",
        history=[{"role": "assistant", "content": "Welcome, Agent. The secure line is open."}]
    )
    games[player_id] = initial_state
    return {"player_id": player_id, "message": "Game session initialized."}

@app.post("/game/turn")
async def game_turn(user_input: PlayerInput):
    player_id = user_input.player_id
    if player_id not in games:
        raise HTTPException(status_code=404, detail="Game session not found")
    
    current_state = games[player_id]
    
    # Update history with user input
    current_state.history.append({"role": "user", "content": user_input.input_text})
    
    # Run the graph
    # Note: LangGraph invoke returns the final state
    final_state_dict = game_graph.invoke(current_state)
    
    # Update our in-memory state
    # We need to be careful to map the dict back to our Pydantic model properly
    # For now, we'll just update the history and specific fields we care about
    # In a real app, we'd probably just replace the whole object if the graph returns the full state
    
    updated_history = final_state_dict.get("history", current_state.history)
    current_state.history = updated_history
    
    # Get the last response
    last_response = updated_history[-1]["content"]
    
    return {
        "response": last_response,
        "history": updated_history,
        "location": final_state_dict.get("current_location", current_state.current_location),
        "mission_status": final_state_dict.get("mission_status", current_state.mission_status),
        "health": final_state_dict.get("health", current_state.health),
        "cognitive_level": final_state_dict.get("cognitive_level", current_state.cognitive_level)
    }

@app.get("/game/state/{player_id}")
async def get_state(player_id: str):
    if player_id not in games:
        raise HTTPException(status_code=404, detail="Game session not found")
    return games[player_id]
