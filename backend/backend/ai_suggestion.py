# ai_suggestions_demo.py

def suggest_alternative(clause):
    if "liable" in clause.lower():
        return clause.replace("not liable", "liable only up to direct damages")
    if "exclusive" in clause.lower():
        return clause.replace("exclusively", "primarily")
    return clause

def generate_suggestions(scored_clauses):
    for c in scored_clauses:
        c["suggestion"] = suggest_alternative(c["clause"])
    return scored_clauses

# Simulated contracts (no JSON file needed)
contracts = [
    {
        "id": 1,
        "title": "Contract A",
        "clauses": [
            "Either party may terminate this agreement with 30 days’ notice.",
            "Company is not liable for indirect damages.",
            "Confidentiality must be maintained for 5 years."
        ]
    },
    {
        "id": 2,
        "title": "Contract B",
        "clauses": [
            "Employee must work exclusively for the company.",
            "Any disputes will be resolved in court of State X.",
            "Company liability limited to direct damages only."
        ]
    }
]

# Simple risk scoring without external files
risk_keywords = ["liable", "exclusive", "penalty", "indirect", "terminate"]

def score_clause(clause):
    score = sum(1 for kw in risk_keywords if kw in clause.lower())
    return min(score, 5)

def score_contract(clauses):
    return [{"clause": c, "risk_score": score_clause(c)} for c in clauses]

# Demo execution
if __name__ == "__main__":
    for contract in contracts:
        print(f"\nContract {contract['id']} - {contract['title']}")
        scored_clauses = score_contract(contract["clauses"])
        suggestions = generate_suggestions(scored_clauses)
        for s in suggestions:
            print(f"Clause: {s['clause']}")
            print(f"Risk Score: {s['risk_score']}")
            print(f"AI Suggestion: {s['suggestion']}")
            print("---")