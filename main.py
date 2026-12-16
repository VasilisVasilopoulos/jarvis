

def greet(name):
        return f"Hello {name}, Jarvis is online"
def main():
    trys=3
    user = input("Enter your name: ").strip()   # strips the question
    while not user and trys > 0:      # keep going while tries are LEFT
        user = input(f"Please enter a valid name {trys} left: ").strip()   # strips the answer
        trys -= 1

    if not user:                         # still empty after the loop?
        print("Out of tries. Please restart the program.")
        return                            # one word: leave main()

    print(greet(user))
if __name__ == "__main__":
    main()

    

