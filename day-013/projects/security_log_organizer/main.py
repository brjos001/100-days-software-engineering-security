import csv

try:
    with open("security.log", "r") as file:
        
        data = file.read()

        if not data:
            print("Security log is empty!")
        else:
            # Don't need this anymore since printing out data individually 
            # print(data)

            logs = data.splitlines()
        
            failed_logins = 0
            successful_logins = 0
            
            organized_logs = []

            headers = ["username", "event", "ip_address"]
            
            for log in logs:
                # print(log)
                parts = log.split(",")

                log_entry = {
                    "username": parts[0],
                    "event": parts[1],
                    "ip_address": parts[2]
                }

                organized_logs.append(log_entry)

                print(log_entry)

                if "failed_login" in log_entry["event"]:
                    failed_logins+=1
                elif "successful_login" in log_entry["event"]:
                    successful_logins+=1

            with open("organized_log.csv", "w") as file:
                writer = csv.DictWriter(file, fieldnames=headers)

                writer.writeheader()

                writer.writerows(organized_logs)


            print("Total failed logins: ", failed_logins)
            print("Total successful logins: ", successful_logins)
            print("Total logins: ", successful_logins + failed_logins)
            

except FileNotFoundError:
    print("File Not Found!")