import csv
import json

failed_logins = {}

with open("login.csv", "r") as file:

    reader = csv.reader(file)

    next(reader)

    for row in reader:

        username = row[0]
        status = row[1]

        if status == "failed":

            if username in failed_logins:
                failed_logins[username] += 1

            else:
                failed_logins[username] = 1



# Save findings to JSON

with open("security_findings.json", "w") as file:

    json.dump(failed_logins, file, indent=4)

print("Security findings saved successfully!")

with open("security_findings.json", "r") as file:

    data = json.load(file)

print("\n==== SECURITY FINDINGS =====")

for username, count in data.items():

    print(username, ":", count, "failed logins")

       