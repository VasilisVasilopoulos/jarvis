

def greet(name):
        return f"Hello {name}, Jarvis is online"
def main():
    trys=3
    user = input("Enter your name: ").strip()   
    while not user and trys > 0:      
        user = input(f"Please enter a valid name {trys} left: ").strip()
        trys -= 1

    if not user:                         
        print("Out of tries. Please restart the program.")
        return                            # one word: leave main()

    print(greet(user))
if __name__ == "__main__":
    main()

    

