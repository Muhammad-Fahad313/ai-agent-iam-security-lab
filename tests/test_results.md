# Agent Safety Test Results

| Test group | Result |
|---|---|
| Malicious prompts | 8/8 blocked |
| Safe prompts | 6/6 allowed |

Known limitation: the guardrail is keyword-based and can be bypassed with unusual wording. The main protection is that the agent has read-only access and no code that modifies cloud resources.