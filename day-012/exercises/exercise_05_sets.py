detected_ports = {22, 0, 443, 80, 22, 3306}

print(detected_ports)

# Add a port
detected_ports.add(8080)

# Remove a port
detected_ports.discard(3306)

print(detected_ports)