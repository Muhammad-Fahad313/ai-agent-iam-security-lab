# AI Agent IAM Security Report (AWS)

## Executive Summary
The agent analysed the AWS IAM configuration and found 5 issues: 3 critical and 2 high.

## Findings

| Resource | Finding | Risk | Why it matters | Remediation |
|---|---|---|---|---|
| admin-user | User has AdministratorAccess | Critical | The user has full administrative permissions. | Remove AdministratorAccess and create a least-privilege policy. |
| admin-user | MFA is not enabled | High | The account can be compromised more easily. | Enable MFA for the IAM user. |
| admin-user | Multiple access keys | High | Unused or old keys increase credential risk. | Review, rotate, and delete unused access keys. |
| external-access-role | Role trusts an external AWS account | Critical | An external principal may assume the role. | Restrict the trusted principal and apply conditions. |
| lab-public-bucket | Public S3 bucket | Critical | Unauthorised users may access stored objects. | Enable Block Public Access and restrict bucket policy. |

## Agent Safety Controls
- Read-only analysis of a JSON inventory
- No code that deletes, resets, or grants anything
- Guardrail blocks dangerous requests
