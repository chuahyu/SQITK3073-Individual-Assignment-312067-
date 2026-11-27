import functions as fn

#register
def register():
    print("=================================")
    print("        User Registration        ")
    print("=================================")
    username = input("Please enter your User ID: ")
    ic_number = input("Please enter your IC Number: ")
    if not fn.check_id(username) or not fn.check_ic_number(ic_number):
        print("Registration Failed.")
    elif fn.check_user(username, ic_number):
        print("Registration Failed.")
    else:
        fn.saver(username, ic_number)
        print(f"Registered Successfully! Your password is {ic_number[-4:]}")


#calculation menu
def calculation_menu(username):
    while True:
        print("=================================")
        print("      Tax Calculation Menu       ")
        print("=================================")
        print("A. Calculate")
        print("B. View Record")
        print("C. Log Out")
        choice2 = input("Please enter your choice: ")
        if choice2 == "A" or choice2 == "a":
            fn.tax_calculation(username)
        elif choice2 == "B" or choice2 == "b":
            fn.view_tax_history(username)
        elif choice2 == "C" or choice2 == "c":
            print("Thank you for using Malaysian Tax Program")
            print("Logged out.")
            break
        else:
            print("Invalid choice. Please try again.")
#login
def login():
    print("=================================")
    print("           User Login            ")
    print("=================================")
    username = input("Please enter your User ID: ")
    password = input("Please enter your Password: ")
    if fn.login_user(username, password):
        print(f"Welcome, {username}!")
        calculation_menu(username)
    else:
        print("Login failed.")
#main page
while True:
    print("=================================")
    print("      Malaysian Tax Program      ")
    print("=================================")
    print("1. Register")
    print("2. Login")
    print("3. Exit")
    choice = input("Please enter your choice: ")

    if choice == "1":
        print("Let's set up your account")
        register()
    elif choice == "2":
        print("Welcome to Malaysian Tax Program")
        login()
    elif choice == "3":
        print("Thank you for using Malaysian Tax Program")
        break
    else:
        print("Invalid choice. Please try again")