security_tools = [
    "Nmap",
    "Wireshark",
    "Burp Suite",
    "Metasploit"
]

print(security_tools)

# Add an element
security_tools.append("Nikto")

# Remove an element
security_tools.remove("Metasploit")

# Display the number of element
print(len(security_tools))

print(security_tools)