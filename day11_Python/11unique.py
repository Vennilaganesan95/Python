# Unique Visitor Tracker

# Set to store unique visitor IPs
visitors = set()

# Function to add a new visitor
def add_visitor(ip):
    visitors.add(ip)
    print(f"Visitor {ip} added.")

# Function to remove blacklisted IP
def remove_blacklisted(ip):
    visitors.discard(ip)
    print(f"Blacklisted IP {ip} removed (if present).")

# Function to display total unique visits
def total_unique_visits():
    print(f"Total Unique Visitors: {len(visitors)}")

# Function to save a backup
def backup_visitors():
    backup = visitors.copy()
    print("Backup created:", backup)
    return backup


# --- Simulation ---
add_visitor("192.168.1.1")
add_visitor("192.168.1.2")
add_visitor("192.168.1.3")
add_visitor("192.168.1.1")  # Duplicate, won't be added again

total_unique_visits()

remove_blacklisted("192.168.1.2")
total_unique_visits()

backup_set = backup_visitors()
