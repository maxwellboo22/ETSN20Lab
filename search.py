while True:
    command = input("> ").split()
    if len(command) == 3 and command[0] == "search":
        pattern, filename = command[1], command[2]
        with open(filename) as f:
            for line in f:
                if pattern in line:
                    print(line, end="")
    elif command != "search":
        print("Wrong command, correct format: search <pattern> <file>")
    False
