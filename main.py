from Handlers import Sign_Up_handler as sign_up
from Handlers import DB_connection_handler as db_connection
from tests import sign_up_tests as sign_up_tests

# print(sign_up.test_env())

#testing


# db_connection.connect_db()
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
                signup = sign_up_tests.test_sign_up(firstname, lastname, email, password)
                otp = sign_up_tests.test_generate_otp()
                print(signup)