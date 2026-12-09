from Handlers import Sign_Up_handler as sign_up
from Handlers import DB_connection_handler as db_connection
from tests import sign_up_tests as sign_up_test
from tests import login_tests as login_test
from Handlers import Books_handler as books
from datetime import date

# print(sign_up.test_env())

#testing


# db_connection.connect_db()
# firstname = input("Enter your first name: ").strip()
#
# if not firstname:
#     print("First name cannot be empty.")
# elif " " in firstname:
#     print("First name cannot contain spaces.")
#     exit(1)
# else:
#     lastname = input("Enter your last name: ").strip()
#
#     if not lastname:
#         print("Last name cannot be empty.")
#     elif " " in lastname:
#         print("Last name cannot contain spaces.")
#         exit(1)
#     else:
#         email = input("Enter your email address: ").strip()
#
#         if not email:
#             print("Email cannot be empty.")
#         elif " " in email:
#             print("Email cannot contain spaces.")
#             exit(1)
#         else:
#             password = input("Enter your password: ")
#
#             if not password.strip():
#                 print("Password cannot be empty.")
#             elif " " in password:
#                 print("Password cannot contain spaces.")
#                 exit(1)
#
#             elif len(password) < 15:
#                 print("Password must be at least 15 characters.")
#                 exit(1)
#             else:
#                 signup = sign_up.SIGN_UP(firstname, lastname, email, password)
#                 print(signup)

# email = input("Enter your email address: ").strip()
# password = input("Enter your password: ")
# login = login_test.LOGIN(email, password)
# print(login)

# all_books = books.GET_ALL_BOOKS()
#
# print("\n" + "=" * 65)
# print("                    BOOKIE LIBRARY CATALOGUE")
# print("=" * 65)
#
# for book in all_books:
#     book_name, author, category, is_rented = book
#
#     status = "Rented" if is_rented else "Available"
#
#     print(f"""
# Book:     {book_name}
# Author:   {author}
# Category: {category}
# Status:   {status}
# {"-" * 65}""")
#
# wanted_book = "The Five People"
#
# book = books.GET_BOOK(wanted_book)
#
# print(book)


# test_rental = books.RENT_BOOK(
#     book_id=11,
#     member_id=1,
#     rent_date=date.today().isoformat()
# )
#
# print(test_rental)


result = books.RETURN_BOOK(
    book_id=11,
    return_date=date.today().isoformat()
)

print(result)