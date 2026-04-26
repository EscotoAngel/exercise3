try:
    username = input("Enter username: ")
    age = int(input("Enter age: "))

    with open("users.txt", "a") as file:
        file.write(username + " - " + str(age) + "\n")

    print("User saved!")

except ValueError:
    print("Invalid age. Please enter a number.")

finally:
    print("Displaying all saved users:")
    try:
        with open("users.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No users found yet.")

    print("System complete.")