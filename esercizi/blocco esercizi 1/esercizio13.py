command = input("Insert a command: ")
match command: 
    case "start":
        print("Start")
    case "stop":
        print("Stop")
    case "exit":
        print("Exit")   
    case default:
        print("Unknown command")