import time # For simulation delay

def get_agent_action(current_location, status_A, status_B):
    """Determines the agent's action based on its current location and room statuses."""
    if current_location == 'A':
        if status_A == 'Dirty':
            return 'Suck'
        else:  
            return 'MoveRight'
    elif current_location == 'B':
        if status_B == 'Dirty':
            return 'Suck'
        else: 
            return 'MoveLeft'

def simulate_vacuum_agent():
    print("--- Simple Reflex Vacuum Agent Simulation ---")
    room_a_status = input("Is Room A Dirty or Clean? (Type 'Dirty' or 'Clean'): ").strip().capitalize()
    while room_a_status not in ['Dirty', 'Clean']:
        room_a_status = input("Invalid input. Please type 'Dirty' or 'Clean' for Room A: ").strip().capitalize()

    room_b_status = input("Is Room B Dirty or Clean? (Type 'Dirty' or 'Clean'): ").strip().capitalize()
    while room_b_status not in ['Dirty', 'Clean']:
        room_b_status = input("Invalid input. Please type 'Dirty' or 'Clean' for Room B: ").strip().capitalize()

    current_location = input("Where should the agent start? (Type 'A' or 'B'): ").strip().capitalize()
    while current_location not in ['A', 'B']:
        current_location = input("Invalid input. Please type 'A' or 'B' for starting location: ").strip().capitalize()
    print(f"Initial State: Agent in {current_location}, Room A is {room_a_status}, Room B is {room_b_status}")

    step = 1
    while True:
        print(f"\nD")

        if room_a_status == 'Clean' and room_b_status == 'Clean':
            print("Both rooms are clean. Agent has finished its task.")
            break

        print(f"Current State: Agent in {current_location}, Room A: {room_a_status}, Room B: {room_b_status}")
        action = get_agent_action(current_location, room_a_status, room_b_status)
        print(f"Agent's Action: {action}")

        if action == 'Suck':
            if current_location == 'A':
                room_a_status = 'Clean'
                print("Result: Room A is now Clean.")
            elif current_location == 'B':
                room_b_status = 'Clean'
                print("Result: Room B is now Clean.")
        elif action == 'MoveRight':
            current_location = 'B'
            print("Result: Agent moved from A to B.")
        elif action == 'MoveLeft':
            current_location = 'A'
            print("Result: Agent moved from B to A.")

        step += 1
        time.sleep(1) # Simulate time passing

# Run the simulation
simulate_vacuum_agent()
