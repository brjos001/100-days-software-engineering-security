# DAY 12 - LESSON 1
# Reading text files

# Method A

# step 1: Open the file
# with open("login.txt", "r") as file:

    # Step 2: Read the contents
#    security_logs = file.read()

# Step 3: Display the contents
# print(security_logs)

# Method B


'''successful = 0
failed = 0

with open("login.txt", "r") as file:

    for line in file:
        log = line.strip()

        if "user1" in log:
            successful += 1

        elif "failed" in log:
            failed += 1

        if "failed" in log:
            print("Failed login detectd:", log.split()[0])

print("\n===== LOGIN REPORT =====")
print("Successful logins:", successful)
print("Failed logins:", failed)'''

# Write mode ("w")

'''with open("security_report.txt", "w") as file:
    file.write("==== SECURITY REPORT ====\n")
    file.write("Successful logins: 2\n")
    file.write("Failed logins: 2\n")

print("Report saved successfully!")'''

# Append mode ("a")

'''with open("security_report.txt", "a") as file:
    file.write("New login detected: admin\n")

print("New event added!")'''

# Autmoatic securtiy logs Challenge

with open("login.txt", "a") as file:
    file.write("hacker login failed\n")

with open("login.txt", "r") as file:
    for line in file:
        print(line.strip())