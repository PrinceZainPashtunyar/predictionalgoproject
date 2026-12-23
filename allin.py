import numpy as np

commandarray = []
transitions = {} #dictionary will store command & subsequents
previous = None #tempvar to store the previous command & handle the initial cmd

while True:
    cmd = input("Enter a command, or 'quit' to quit: ")
    if cmd.isalpha():
        if cmd=="quit": 
            print(commandarray)
            print('')
            
            unique, counts = np.unique(commandarray, return_counts=True)
            duplicates = {
                str(value): int(count)
                for value, count in zip(unique[counts > 1], counts[counts > 1])}
            
            print(duplicates)
            print('')
            print(transitions)
            break
        else:
            command = str.capitalize(str.lower(cmd))
            commandarray.append(command)
            if previous is not None: #checks if there is a previous command
                if previous not in transitions: #checks to see if prev command hasn't been recorded
                    transitions[previous] = {} # ^ creates empty inner dict for it
            
                transitions[previous][command] = ( #inner dict for the previous, find the count for current command.
                    transitions[previous].get(command, 0) + 1 #adds one & initializes if it hasn't been created
                    )

            previous = command
            next_commands = transitions.get(command, {})
            if next_commands:
                total = sum(next_commands.values())

                for next_command, count in sorted(
                    next_commands.items(),
                    key=lambda item: (-item[1], item[0])
                ):
                    percentage = count / total * 100 
                    print(f"Possible next command: {next_command} ({percentage:.1f}%)")
            else:
                print("Not enough history to predict yet.")

    else:
        print("Only alphabetical characters, plz.")