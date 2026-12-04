
try:
    with open("security_logs.csv", "r") as file:
        data = file.read()
        print(data)

        if not data:
            print("Security log is empty!")
        else:
            print(data)

except FileNotFoundError:
    print("Security log file not found!")

except PermissionError:
    print("Permission denied!")

