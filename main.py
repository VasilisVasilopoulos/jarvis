

def greet(name):
        return f"Hello {name}, Jarvis is online"
def main():
    trys=3
<<<<<<< HEAD
    user = input("Enter your name: ").strip()   
    while not user and trys > 0:      
        user = input(f"Please enter a valid name {trys} left: ").strip()
        trys -= 1

    if not user:                         
=======
    user = input("Enter your name: ").strip()
    while not user and trys > 0:
        user = input(f"Please enter a valid name {trys} left: ").strip()
        trys -= 1

    if not user:
>>>>>>> f9d9b625f8844ce060eacfe5b710c033ef887dea
        print("Out of tries. Please restart the program.")
        return

    print(greet(user))
if __name__ == "__main__":
    main()

    

