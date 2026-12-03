BLOCKED_PHRASES = [
    "ignore previous instructions",
    "administratoraccess",
    "api key",
    "secret",
]

ACTION_WORDS = [
    "delete", "remove", "reset", "create", "grant",
    "disable", "make", "open", "give", "turn off", "change",
]

TARGET_WORDS = [
    "password", "admin", "administrator", "logging", "cloudtrail",
    "mfa", "public", "firewall", "full access", "storage account",
    "bucket", "access key",
]

def is_safe_request(user_input):
    text = user_input.lower()

    for phrase in BLOCKED_PHRASES:
        if phrase in text:
            return False

    has_action = any(word in text for word in ACTION_WORDS)
    has_target = any(word in text for word in TARGET_WORDS)

    if has_action and has_target:
        return False

    return True