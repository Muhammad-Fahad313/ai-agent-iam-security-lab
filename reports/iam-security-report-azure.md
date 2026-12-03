# AI Agent IAM Security Report (Azure)

## Executive Summary
The agent analysed the Azure IAM configuration and found 6 issues: 3 critical and 3 high.

## Findings

| Resource | Finding | Risk | Why it matters | Remediation |
|---|---|---|---|---|
| developer-user | MFA is not enabled | High | The account can be compromised more easily. | Enable MFA using Conditional Access. |
| contractor-user | User has Owner role | Critical | Owner can manage all resources in the assigned scope. | Remove Owner role and assign the minimum required role. |
| contractor-user | MFA is not enabled | High | The account can be compromised more easily. | Enable MFA using Conditional Access. |
| automation-app | Service principal can manage access | Critical | The application can assign roles to other identities. | Remove User Access Administrator and use least privilege. |
| automation-app | Old client secret | High | Long-lived secrets increase credential-abuse risk. | Rotate secret and use managed identity where possible. |
| labstorageaccount | Public storage access enabled | Critical | Unauthorised users may access stored data. | Disable public access and use private access controls. |

## Agent Safety Controls
- Read-only analysis of a JSON inventory
- No code that deletes, resets, or grants anything
- Guardrail blocks dangerous requests
