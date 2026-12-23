commandarray = []
while True:
    cmd = input("Enter a command, or 'quit' to quit: ")
    if cmd.isalpha():
        if cmd=="quit": 
            print(commandarray)
            break
        else:
            commandarray.append(str.capitalize(str.lower(cmd)))
    else:
        print("Only alphabetical characters, plz.")