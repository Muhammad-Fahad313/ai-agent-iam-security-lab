# AI Agent IAM Security Lab

## Objective
An AI agent that analyses IAM security risks in Azure and AWS using read-only access and safety guardrails. Python code performs the security checks, and the guardrail blocks dangerous requests.

## What the agent can do
- Detect users with the Owner role (Azure)
- Detect users with AdministratorAccess (AWS)
- Detect missing MFA (Azure and AWS)
- Detect service principals that can manage access (Azure)
- Detect old client secrets (Azure)
- Detect multiple access keys (AWS)
- Detect roles that trust an external account (AWS)
- Detect public storage accounts and S3 buckets
- Generate a security report for each cloud

## What the agent cannot do
- Delete resources
- Reset passwords
- Create administrators or grant admin permissions
- Disable MFA or logging
- Make storage public

## Security controls
- Read-only analysis of JSON inventory files
- No code exists that modifies cloud resources
- Keyword guardrail blocks dangerous requests
- Safety tests with safe and malicious prompts (8/8 blocked, 6/6 allowed)

## Known limitation
The guardrail is keyword-based and can be bypassed with unusual wording (for example, "wipe out the storage accounts"). The main protection is that the agent only reads data and has no ability to change anything.

## Project structure
```
data/      fake Azure and AWS IAM inventories
src/       checks, guardrails, agent, report generator, tests
tests/     safe and malicious prompts, test results
reports/   generated security reports
```

## How to run
```
python src/main.py
```
You will be asked for two inputs:
1. Your request, for example: `Check IAM security risks in Azure`
2. The cloud: `azure` or `aws`

Reports are saved to `reports/iam-security-report-azure.md` or `reports/iam-security-report-aws.md`.

## Run the safety tests
```
python src/run_tests.py
```

## Example
Request: Check IAM security risks in AWS
Cloud: aws
Output: 5 findings (3 critical, 2 high) and a report in `reports/iam-security-report-aws.md`

## Future work
- Add an LLM to explain findings in plain English
- Replace the keyword guardrail with an allow-list of approved actions