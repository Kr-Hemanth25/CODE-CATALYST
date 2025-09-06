import json

def load_contracts(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

def extract_clauses(contract):
    return contract.get("clauses", [])

# Example usage
if __name__ == "__main__":
    contracts = load_contracts("../data/sample_contracts.json")
    for c in contracts:
        print(f"Contract {c['id']} Clauses:")
        for clause in extract_clauses(c):
            print("-", clause)