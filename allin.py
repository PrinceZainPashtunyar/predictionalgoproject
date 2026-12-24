import json
from pathlib import Path
#Changed to a running count, so numpy not really necessary.

MEMORY_FILE = Path("prediction_memory.json")

def load_memory():
    try:
        with MEMORY_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

memory = load_memory()

commandarray = []
command_counts = memory.get("command_counts", {})
transitions = memory.get("transitions", {})
baseline_attempts = memory.get("baseline_attempts", 0)
baseline_hits = memory.get("baseline_hits", 0)
transition_attempts = memory.get("transition_attempts", 0)
transition_hits = memory.get("transition_hits", 0)

previous = memory.get("previous")
baseline_guess = memory.get("baseline_guess")
transition_guess = memory.get("transition_guess")

def save_memory():
    memory_data = {
        "command_counts": command_counts,
        "transitions": transitions,
        "baseline_attempts": baseline_attempts,
        "baseline_hits": baseline_hits,
        "transition_attempts": transition_attempts,
        "transition_hits": transition_hits,
        "previous": previous,
        "baseline_guess": baseline_guess,
        "transition_guess": transition_guess
    }
    with MEMORY_FILE.open("w", encoding="utf-8") as file:
        json.dump(memory_data, file, indent=4)

while True:
    cmd = input("Enter a command, or 'quit' to quit: ").strip().lower().capitalize()
    if not cmd:
        continue #ignores empty input lel

    if cmd == "Quit": 
        print(commandarray)
        print('')
        
        duplicates = {
            command: count
            for command, count in command_counts.items()
            if count > 1
        }
        
        print(duplicates)
        print('')
        print(transitions)

        if baseline_attempts:
            baseline_accuracy = baseline_hits / baseline_attempts
            print(f"Baseline accuracy: {baseline_hits}/{baseline_attempts} ({baseline_accuracy:.1%})")
        else:
            print("Baseline accuracy: N/A (no attempts)")

        if transition_attempts:
            transition_accuracy = transition_hits / transition_attempts
            print(f"Transition accuracy: {transition_hits}/{transition_attempts} ({transition_accuracy:.1%})")
        else:
            print("Transition accuracy: N/A (no attempts)")
        break

    if cmd.isalpha():
        command = cmd

        if baseline_guess is not None:
            baseline_attempts += 1
            if baseline_guess == command:
                baseline_hits += 1

        if transition_guess is not None:
            transition_attempts += 1
            if transition_guess == command:
                transition_hits += 1

        commandarray.append(command)
        command_counts[command] = command_counts.get(command, 0) + 1
        if previous is not None: #checks if there is a previous command
            if previous not in transitions: #checks to see if prev command hasn't been recorded
                transitions[previous] = {} # ^ creates empty inner dict for it
        
            transitions[previous][command] = ( #inner dict for the previous, find the count for current command.
                transitions[previous].get(command, 0) + 1 #adds one & initializes if it hasn't been created
                )
        
        previous = command
        baseline_ranked = sorted(
            command_counts.items(),
            key=lambda item: (-item[1], item[0])
        )
        baseline_guess = baseline_ranked[0][0] if baseline_ranked else None

        next_commands = transitions.get(command, {})
        transition_ranked = sorted(
            next_commands.items(),
            key=lambda item: (-item[1], item[0])
        )
        transition_guess = transition_ranked[0][0] if transition_ranked else None

        save_memory()

        if next_commands:
            total = sum(next_commands.values())
            for next_command, count in transition_ranked[:3]:
                percentage = count / total * 100 
                print(f"Possible next command: {next_command} ({percentage:.1f}%)")
        else:
            total = sum(command_counts.values())
            for suggested_command, count in baseline_ranked[:3]:
                percentage = count / total * 100
                print(f"Possible command: {suggested_command} ({percentage:.1f}%)")
                # essentially gives a prediction based on low info instead of just saying "no suggestions" when there is no previous command to base it on.

    else:
        print("Only alphabetical characters, plz.")