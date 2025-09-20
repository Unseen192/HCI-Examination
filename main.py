def main():
    print("Welcome to the GPS Tracker Simulation!")
    print("Available commands: N, S, E, W, or type 'STOP' to end")
    print("You can also use full words like 'north', 'south', etc.")
    print("You are currently at position (0, 0)")
    
    # Initialize position
    x, y = 0, 0
    
    while True:
        command = input("Enter direction command: ").strip().lower()
        
        # Check if user wants to stop
        if command == "stop":
            break
            
        # Process direction commands
        if command in ['n', 'north']:
            y += 1
            print(f"Moved North. Current position: ({x}, {y})")
        elif command in ['s', 'south']:
            y -= 1
            print(f"Moved South. Current position: ({x}, {y})")
        elif command in ['e', 'east']:
            x += 1
            print(f"Moved East. Current position: ({x}, {y})")
        elif command in ['w', 'west']:
            x -= 1
            print(f"Moved West. Current position: ({x}, {y})")
        else:
            print("Invalid command. Please use N, S, E, W, or type 'STOP' to end.")
    
    # Final output
    print(f"\nSession ended. Final position: ({x}, {y})")
    
    if x == 0 and y == 0:
        print("You returned to the origin!")
    else:
        print("You did not return to the origin.")

if __name__ == "__main__":
    main()