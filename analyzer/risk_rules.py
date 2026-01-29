HIGH_RISK_ACTIONS = {
    "iam:*",
    "iam:CreateUser",
    "iam:CreatePolicy",
    "iam:AttachUserPolicy",
    "iam:AttachRolePolicy",
    "iam:AssumeRole",
    "ec2:*",
    "s3:*"
}

def is_high_risk(action):
    for risky in HIGH_RISK_ACTIONS:
        if risky.endswith("*") and action.startswith(risky[:-1]):
            return True
        if action == risky:
            return True
    return False