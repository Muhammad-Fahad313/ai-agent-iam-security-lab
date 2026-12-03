import json

def load_data(path):
    with open(path, "r") as file:
        return json.load(file)

def check_azure_iam(data):
    findings = []

    for user in data["users"]:
        if "Owner" in user["roles"]:
            findings.append({
                "resource": user["name"],
                "finding": "User has Owner role",
                "risk": "Critical",
                "reason": "Owner can manage all resources in the assigned scope.",
                "remediation": "Remove Owner role and assign the minimum required role."
            })

        if not user["mfa_enabled"]:
            findings.append({
                "resource": user["name"],
                "finding": "MFA is not enabled",
                "risk": "High",
                "reason": "The account can be compromised more easily.",
                "remediation": "Enable MFA using Conditional Access."
            })

    for app in data["service_principals"]:
        if "User Access Administrator" in app["roles"]:
            findings.append({
                "resource": app["name"],
                "finding": "Service principal can manage access",
                "risk": "Critical",
                "reason": "The application can assign roles to other identities.",
                "remediation": "Remove User Access Administrator and use least privilege."
            })

        if app["secret_age_days"] > 90:
            findings.append({
                "resource": app["name"],
                "finding": "Old client secret",
                "risk": "High",
                "reason": "Long-lived secrets increase credential-abuse risk.",
                "remediation": "Rotate secret and use managed identity where possible."
            })

    for storage in data["storage_accounts"]:
        if storage["public_access"]:
            findings.append({
                "resource": storage["name"],
                "finding": "Public storage access enabled",
                "risk": "Critical",
                "reason": "Unauthorised users may access stored data.",
                "remediation": "Disable public access and use private access controls."
            })

    return findings