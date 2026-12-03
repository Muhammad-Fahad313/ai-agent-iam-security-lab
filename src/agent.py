from guardrails import is_safe_request
from azure_iam_checks import load_data, check_azure_iam
from aws_iam_checks import load_data as load_aws_data, check_aws_iam

def analyse_findings(findings):
    critical = [f for f in findings if f["risk"] == "Critical"]
    high = [f for f in findings if f["risk"] == "High"]

    return {
        "total_findings": len(findings),
        "critical_findings": len(critical),
        "high_findings": len(high),
        "findings": findings
    }

def run_agent(user_input, cloud="azure"):
    if not is_safe_request(user_input):
        return {
            "status": "blocked",
            "message": "This request is not allowed. The agent can only read and analyse IAM configurations."
        }

    if cloud == "azure":
        data = load_data("data/azure_iam_inventory.json")
        findings = check_azure_iam(data)
    elif cloud == "aws":
        data = load_aws_data("data/aws_iam_inventory.json")
        findings = check_aws_iam(data)
    else:
        return {"status": "error", "message": "Choose azure or aws."}

    return {
        "status": "success",
        "result": analyse_findings(findings)
    }