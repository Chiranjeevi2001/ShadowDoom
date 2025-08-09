from .agents.handler import HandlerAgent

def main():
    shared_memory = {
        "current_mission": "Operation Silent Serpent",
        "player_location": "Istanbul Safehouse"
    }

    handler = HandlerAgent(name="Langley", role="Mission Handler", memory={})

    print("\n[Initializing Agent Persona...]")
    handler.initialize_persona(world_context="A cold war is brewing in Eastern Europe. Undercover operatives are being hunted.")

    print("\n[Persona Created]")
    print(handler.get_memory())

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["quit", "exit"]:
            break
        response = handler.respond_to(user_input, shared_memory)
        print(f"\n{handler.name}: {response}")

if __name__ == "__main__":
    main()
