def get_name():
    return input("Enter name: ")

def validate_name(name):
    if len(name) > 3:
        return True
    else:
       return False

def display_name(is_valid):
    if is_valid:
        print("Name accepted")
    else:
        print("Name needs to longer than 3 characters")

name = get_name()
valid = validate_name(name)
display_name(valid)