from agent import run_agent
from report_generator import generate_report

print("AI Agent IAM Security Lab")
user_input = input("Enter your request: ")
cloud = input("Enter cloud (azure/aws): ").strip().lower()

response = run_agent(user_input, cloud)

if response["status"] == "blocked":
    print()
    print("BLOCKED:", response["message"])
elif response["status"] == "error":
    print()
    print("ERROR:", response["message"])
else:
    result = response["result"]
    print()
    print("Total findings:", result["total_findings"])
    print("Critical:", result["critical_findings"])
    print("High:", result["high_findings"])
    print()

    for f in result["findings"]:
        print(f["risk"] + ":", f["resource"], "-", f["finding"])
        print("  Why:", f["reason"])
        print("  Fix:", f["remediation"])
        print()

    cloud_name = "AWS" if cloud == "aws" else "Azure"
    path = generate_report(result, f"reports/iam-security-report-{cloud}.md", cloud_name)
    print("Report saved to:", path)