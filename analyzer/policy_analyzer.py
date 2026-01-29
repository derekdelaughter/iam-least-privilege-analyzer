from analyzer.risk_rules import is_high_risk

def analyze_policy(policy):
    findings = {
        "wildcard_actions": [],
        "wildcard_resources": [],
        "high_risk_actions": []
    }

    statements = policy.get("Statement", [])

    for stmt in statements:
        actions = stmt.get("Action", [])
        resources = stmt.get("Resource", [])

        if isinstance(actions, str):
            actions = [actions]
        if isinstance(resources, str):
            resources = [resources]
        
        for action in actions:
            if "*" in action:
                findings["wildcard_actions"].append(action)
            if is_high_risk(action):
                findings["high_risk_actions"].append(action)
        
        for resource in resources:
            if resource == "*" or resource.endswith(":*"):
                findings["wildcard_resources"].append(resource)
    
    return findings
