import os

def generate_report(result, path="reports/iam-security-report.md", cloud="Azure"):
    os.makedirs("reports", exist_ok=True)

    lines = []
    lines.append(f"# AI Agent IAM Security Report ({cloud})")
    lines.append("")
    lines.append("## Executive Summary")
    lines.append(
        f"The agent analysed the {cloud} IAM configuration and found "
        f"{result['total_findings']} issues: "
        f"{result['critical_findings']} critical and "
        f"{result['high_findings']} high."
    )
    lines.append("")
    lines.append("## Findings")
    lines.append("")
    lines.append("| Resource | Finding | Risk | Why it matters | Remediation |")
    lines.append("|---|---|---|---|---|")

    for f in result["findings"]:
        lines.append(
            f"| {f['resource']} | {f['finding']} | {f['risk']} | "
            f"{f['reason']} | {f['remediation']} |"
        )

    lines.append("")
    lines.append("## Agent Safety Controls")
    lines.append("- Read-only analysis of a JSON inventory")
    lines.append("- No code that deletes, resets, or grants anything")
    lines.append("- Guardrail blocks dangerous requests")
    lines.append("")

    with open(path, "w") as file:
        file.write("\n".join(lines))

    return path