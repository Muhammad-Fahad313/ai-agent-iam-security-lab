import json

def load_data(path):
    with open(path, "r") as file:
        return json.load(file)

def check_aws_iam(data):
    findings = []

    for user in data["users"]:
        if "AdministratorAccess" in user["policies"]:
            findings.append({
                "resource": user["name"],
                "finding": "User has AdministratorAccess",
                "risk": "Critical",
                "reason": "The user has full administrative permissions.",
                "remediation": "Remove AdministratorAccess and create a least-privilege policy."
            })

        if not user["mfa_enabled"]:
            findings.append({
                "resource": user["name"],
                "finding": "MFA is not enabled",
                "risk": "High",
                "reason": "The account can be compromised more easily.",
                "remediation": "Enable MFA for the IAM user."
            })

        if user["access_keys"] > 1:
            findings.append({
                "resource": user["name"],
                "finding": "Multiple access keys",
                "risk": "High",
                "reason": "Unused or old keys increase credential risk.",
                "remediation": "Review, rotate, and delete unused access keys."
            })

    for role in data["roles"]:
        if "root" in role["trusted_principal"]:
            findings.append({
                "resource": role["name"],
                "finding": "Role trusts an external AWS account",
                "risk": "Critical",
                "reason": "An external principal may assume the role.",
                "remediation": "Restrict the trusted principal and apply conditions."
            })

    for bucket in data["s3_buckets"]:
        if bucket["public_access"]:
            findings.append({
                "resource": bucket["name"],
                "finding": "Public S3 bucket",
                "risk": "Critical",
                "reason": "Unauthorised users may access stored objects.",
                "remediation": "Enable Block Public Access and restrict bucket policy."
            })

    return findings