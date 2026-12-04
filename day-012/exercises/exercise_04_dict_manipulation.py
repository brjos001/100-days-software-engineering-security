finding = {
    "id": 1,
    "name": "Weak Password",
    "severity": "Medium",
    "status": "Open"
}

# Update severity
finding["severity"] = "High"

# Add a new field
finding["affected_assest"] = "Web Server"

# Update status
finding["status"] = "In Progress"

# Display dictionary
print(finding)

# Remove a field
finding.pop("affected_assest")

print(finding)