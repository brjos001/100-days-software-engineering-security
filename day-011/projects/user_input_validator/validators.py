def validate_username(username):
    return len(username.strip()) >= 3


def validate_email(email):
    return "@" in email and "." in email.split("@")[-1]


def validate_password(password):
    return len(password) >= 8


def validate_age(age):
    try:
        age = int(age)
        return age >= 18
    except ValueError:
        return False