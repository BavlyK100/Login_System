# main.py


# Import functions from users.py
from users import register_user, login_user



# Main menu function
def menu():

    while True:

        print("\n====================")
        print(" Login System")
        print("====================")

        print("1. Sign up")
        print("2. Login")
        print("3. Exit")


        choice = input("Choose: ")


        # SIGN UP
        if choice == "1":

            print("\n--- Create Account ---")

            username = input("Username: ")
            email = input("Email: ")
            password = input("Password: ")


            success, message = register_user(
                username,
                email,
                password
            )


            print(message)



        # LOGIN
        elif choice == "2":

            print("\n--- Login ---")

            email = input("Email: ")
            password = input("Password: ")


            success, message = login_user(
                email,
                password
            )


            print(message)



        # EXIT
        elif choice == "3":

            print("Goodbye!")
            break


        else:
            print("Invalid choice!")



# Start the program
menu()