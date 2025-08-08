**Shadow Doom - Eternal**

_An AI Powered Game designed to keep you on your toes as you go through a Spy Adventure!_

Project Structure:

1. Backend: Folder containing backend logic
2. Frontend: Folder containing frontend logic
3. Data: World Setup Data (locations, factions, roles)
4. logs: for saving in-game interactions

More to Follow!
 
Component Design
1. MCP Memory Layer
Holds long-term world memory

Implemented as:

In-memory dict

Auto-saved to ./data/memory.json

Functions:

get_context(agent_id)

update_context(agent_id, key, value)

get_world_state()

2. Agent System
Each agent = Python class with:

Persona

Private memory

Access to shared memory via MCP

Dialogue method: respond_to(player_input, memory_context)

3. LLM Integration
Use OpenRouter or Cohere Python SDK

Simple REST calls to generate agent responses

Shared rate-limit-aware client

4. Action Parser
Simple command parser:

Regex + spaCy for NLP

Maps commands like "sneak into the compound" → action = "sneak", target = "compound"

Used to update state + inform agents

5. Game State Engine
Tracks:

Player status (location, inventory, trust levels)

Agent relationships

Mission progress

Stores updates via TinyDB or plain JSON

How to Run (Dev Plan)
Install backend dependencies

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt


Start backend


uvicorn backend.main:app --reload

Test CLI version


python backend/cli_runner.py

(Optional) Install frontend & run React

cd frontend && npm install && npm run dev

Requirements.txt (Backend)
txt
Copy
Edit
fastapi
uvicorn
openrouter  # or cohere
python-dotenv
tinydb
spacy
httpx