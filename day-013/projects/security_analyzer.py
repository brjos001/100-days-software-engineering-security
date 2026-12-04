from datetime import datetime

successful = 0 
failed = 0

failed_users = []

with open("../exercises/login.txt", "r") as file:
    for line in file:
        log = line.strip()

        if "successful" in log:
            successful += 1

        elif "failed" in log:
            failed += 1

            username = log.split()[0]
            failed_users.append(username)

unique_users = set(failed_users)

for username in unique_users:
    if failed_users.count(username) >= 3:
        print("WARNING: Multiple failed logins:", username)            

with open("../exercises/security_report.txt", "w") as file:

    file.write("==== SECURITY REPORT =====\n")
    file.write(f"Successful logins: {successful}\n")
    file.write(f"Failed logins: {failed}\n")

    file.write("\nFailed login users:\n")

    for username in failed_users:
        file.write(username + "\n")

    file.write("\n ==== SECURITY ALERTS ====\n")

    timestamp = datetime.now()

    file.write(f"\nAlert generated: {timestamp}\n")

    for username in set(failed_users):
        if failed_users.count(username) >= 3:
            file.write(f"WARNING: Multiple failed logins: {username}\n")

print("Security report generated!")