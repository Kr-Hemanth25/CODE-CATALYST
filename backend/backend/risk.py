# risk_scoring_demo.py

# Risk keywords
risk_keywords = ["liable", "exclusive", "penalty", "indirect", "terminate"]

def score_clause(clause):
    score = sum(1 for kw in risk_keywords if kw in clause.lower())
    return min(score, 5)  # Risk score 0-5

def score_contract(clauses):
    return [{"clause": c, "risk_score": score_clause(c)} for c in clauses]

# Simulated contracts (no JSON needed)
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

# Demo execution
if __name__ == "__main__":
    for contract in contracts:
        scored_clauses = score_contract(contract["clauses"])
        print(f"\nContract {contract['id']} - {contract['title']} Risk Scores:")
        for s in scored_clauses:
            print(f"Clause: {s['clause']}")
            print(f"Risk Score: {s['risk_score']}")