POLICIES = {
    "max_risk_score": 3  # Threshold for automatic flag
}

def is_clause_flagged(score):
    return score >= POLICIES["max_risk_score"]

def update_policy(key, value):
    POLICIES[key] = value