from .agents.handler import HandlerAgent

def main():
    shared_memory = {
        "current_mission": "Operation Silent Serpent",
        "player_location": "Istanbul Safehouse"
    }

    handler = HandlerAgent(
        name="Langley",
        role="Mission Handler",
        memory={"trust_level": "high"}
    )

    user_input = input("You: ")
    response = handler.respond_to(user_input, shared_memory)
    print(f"\n{handler.name}: {response}")

if __name__ == "__main__":
    main()
