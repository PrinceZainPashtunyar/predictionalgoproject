import numpy as np

commandarray = []
while True:
    cmd = input("Enter a command, or 'quit' to quit: ")
    if cmd.isalpha():
        if cmd=="quit": 
            print(commandarray, end='\n')
            print('')
            transitions = {} # dictionary will store command & subsequents
            previous = None #tempvar to store the previous command & handle the initial cmd

            for command in commandarray: #goes through all commands in commandarray
                if previous is not None: #checks if there is a previous command
                    if previous not in transitions: #checks to see if prev command hasn't been recorded
                        transitions[previous] = {} # ^ creates empty inner dict for it

                    transitions[previous][command] = ( #inner dict for the previous, find the count for current command.
                        transitions[previous].get(command, 0) + 1 #adds one & initializes if it hasn't been created
                    )

                previous = command #updates previous to the next value, which helps it stop at the end too

            unique, counts = np.unique(commandarray, return_counts=True)
            duplicates = {
                str(value): int(count)
                for value, count in zip(unique[counts > 1], counts[counts > 1])}
            print(duplicates, end='\n')
            print('')
            print(transitions)
            break
        else:
            commandarray.append(str.capitalize(str.lower(cmd)))

    else:
        print("Only alphabetical characters, plz.")