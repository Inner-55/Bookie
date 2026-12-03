from Handlers import Sign_Up_handler as sign_up

#print(Sign_Up_handler.test_env())

#testing



firstname = input("Enter your first name: ").strip()

if not firstname:
    print("First name cannot be empty.")
elif " " in firstname:
    print("First name cannot contain spaces.")
    exit(1)
else:
    lastname = input("Enter your last name: ").strip()

    if not lastname:
        print("Last name cannot be empty.")
    elif " " in lastname:
        print("Last name cannot contain spaces.")
        exit(1)
    else:
        email = input("Enter your email address: ").strip()

        if not email:
            print("Email cannot be empty.")
        elif " " in email:
            print("Email cannot contain spaces.")
            exit(1)
        else:
            password = input("Enter your password: ")

            if not password.strip():
                print("Password cannot be empty.")
            elif " " in password:
                print("Password cannot contain spaces.")
                exit(1)

            elif len(password) < 15:
                print("Password must be at least 15 characters.")
                exit(1)
            else:
                print("Input validation successful.")

signup = sign_up.Sign_Up(firstname,lastname,email,password)