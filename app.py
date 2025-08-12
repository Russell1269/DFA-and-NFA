# Simple DFA Simulator

def get_dfa():
    # Get states
    states = input("Enter states (space-separated): ").split()

    # Get input symbols
    keys = input("Enter keys/symbols (space-separated): ").split()

    # Get final (accept) state
    final_state = input("Enter final/accept state: ")

    # Build transition table
    transitions = {}
    for state in states:
        transitions[state] = {}
        for key in keys:
            next_state = input(f"From {state} if '{key}' go to: ")
            transitions[state][key] = next_state

    return states, keys, final_state, transitions


def run_dfa(states, keys, final_state, transitions):
    start_state = states[0]  # Start from first state
    while True:
        string = input("\nString to check (or 'exit' to quit): ")
        if string.lower() == "exit":
            break

        current_state = start_state
        path = [current_state]

        # Process each symbol
        for symbol in string:
            if symbol not in keys:
                print(f"Invalid symbol '{symbol}' - rejecting string.")
                break
            current_state = transitions[current_state][symbol]
            path.append(current_state)
        else:  # Only runs if no 'break'
            if current_state == final_state:
                print(f"ACCEPTED: {' --> '.join(path)}")
            else:
                print(f"REJECTED: {' --> '.join(path)}")


if __name__ == "__main__":
    states, keys, final_state, transitions = get_dfa()
    run_dfa(states, keys, final_state, transitions)
    
