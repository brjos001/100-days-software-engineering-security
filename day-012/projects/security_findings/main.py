findings = []

unique_assets = set()

def add_finding(finding_id, name, severity, asset, status):

    # Check for duplicate IDs
    for finding in findings:
       if finding["id"] == finding_id:
           print("Duplicate ID found")

    # Create finding dictionary
    new_finding = {
        "id": finding_id,
        "name": name,
        "severity": severity,
        "asset": asset,
        "status": status
    }

    # Add finding to list
    findings.append(new_finding)

    # Add affected asset to set

    unique_assets.add(new_finding["asset"])


def display_findings():

    for finding in findings:
        print("--------------------")
        print(f"ID: {finding['id']}")
        print(f"Name: {finding['name']}")
        print(f"Severity: {finding['severity']}")
        print(f"Asset: {finding['asset']}")
        print(f"Status: {finding['status']}")


def filter_by_severity(severity):

    # Display findings matching the selected severity

    found = False
    
    for finding in findings:
        if finding["severity"] == severity:
            print("Found: ", finding["name"])

        found = True

    if not found:
        print("No findings found for this severity")


def update_status(finding_id, new_status):

    # Find the matching finding and update its status

    found = False

    for finding in findings:
        if finding["id"] == finding_id:
            
            finding["status"] = new_status

            print("Finding update")

            found = True

            return
         
    if not found:
        print("No findings found for this severity")




def display_unique_assets():

    print("Affected assets:")

    for asset in unique_assets:
        print(asset)


# Sample findings

add_finding(
    1,
    "SQL Injection",
    "High",
    "Web Server",
    "Open"
)

add_finding(
    2,
    "Weak Password",
    "Medium",
    "Authentication Server",
    "Open"
)

add_finding(
    3,
    "Cross-Site Scripting",
    "High",
    "Web Server",
    "In Progress"
)


# Test the program

display_findings()

filter_by_severity("High")

update_status(1, "Closed")

display_unique_assets()