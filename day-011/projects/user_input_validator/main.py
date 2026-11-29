from validators import (
    validate_username,
    validate_email,
    validate_password,
    validate_age
)

print("=== USER REGISTRATION ===")

username = input("Enter username: ")
email = input("Enter email: ")
password = input("Enter password: ")
age = input("Enter age: ")

if not validate_username(username):
    print("Invalid username: Minimum 3 characters.")

elif not validate_email(email):
    print("Invalid email address.")

elif not validate_password(password):
    print("Invalid password: Minimum 8 characters.")

elif not validate_age(age):
    print("Invalid age: You must be 18 or older.")

else:
    print("Registration successful!")