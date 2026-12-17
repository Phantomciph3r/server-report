import json
import csv
def load_servers(path):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Could not find {path}")
        return None

def count_servers(servers):
    running = 0
    stopped = 0
    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1
    return running, stopped

def missing_owner(servers):
    names = []
    for server in servers:
        if "owner" not in server["tags"]:
            names.append(server["name"])
    return names
def high_cpu(servers):
    found = []
    for server in servers:
        if server["cpu"] >= 80:
            found.append(server)
    return found

def save_report(servers, path):
    with open(path, "w", newline="")as f:
        writer = csv.DictWriter(f, fieldnames=["name", "env", "status", "cpu"], extrasaction="ignore") 
        writer.writeheader()
        writer.writerows(servers)
servers = load_servers("servers.json")
if servers:
    print(f"Servers: {len(servers)}") 
    running, stopped = count_servers(servers)
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    names = missing_owner(servers)
    print(f"Missing owner tag: {', '.join(names)}")
    flagged = high_cpu(servers)
    cpu_names = [server["name"] for server in flagged]
    print(f"High CPU (80%+): {', '. join(cpu_names)}")
    save_report(flagged, "report.csv")
    print("Report saved to report.csv")