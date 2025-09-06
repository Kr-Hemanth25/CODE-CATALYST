import json
from datetime import datetime

AUDIT_FILE = "../data/audit_log.json"

def log_action(contract_id, clause, action, user="Lawyer1"):
    try:
        with open(AUDIT_FILE, 'r') as f:
            logs = json.load(f)
    except:
        logs = []
    
    logs.append({
        "timestamp": datetime.now().isoformat(),
        "contract_id": contract_id,
        "clause": clause,
        "action": action,
        "user": user
    })
    
    with open(AUDIT_FILE, 'w') as f:
        json.dump(logs, f, indent=4)

# Example
if __name__== "__main__":
    log_action(1, "Company is not liable for indirect damages.", "Accepted suggestion")