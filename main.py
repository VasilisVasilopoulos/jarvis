from datetime import datetime

def greet(name):
        return f"Hello {name}, Jarvis is online"

def handle_command(command):
     if command == "what is the time":
            return f"The current time is {datetime.now().strftime('%H:%M:%S')}"
     elif command == "hello":
            return "Hello! How can I assist you today?"
     elif command == "exit":
            return "Exiting the program. Goodbye!"
     else:
            return "I'm sorry, I don't understand that command yet."
     

def main():
    trys=3
    user = input("Enter your name: ").strip()   
    while not user and trys > 0:      
        user = input(f"Please enter a valid name {trys} left: ").strip()
        trys -= 1

    if not user:                         
        print("Out of tries. Please restart the program.")
        return       

    print(greet(user))

    while True:
             command=input("what can i do for you? ").strip().lower()
             result = handle_command(command)
             if command == "exit":
                print(result)
                break
             else:
                result
                print(result)
                   
if __name__ == "__main__":
    main()

    

