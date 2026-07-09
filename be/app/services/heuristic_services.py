SPAM_KEYWORDS = [
    "lottery",
    "prince",
    "seo services",
    "free money",
]

CRITICAL_KEYWORDS = [
    "ransomware",
    "cease and desist",
    "legal action",
    "lawsuit",
    "P0",
]

SECURITY_KEYWORDS = [
    "suspicious login",
    "breach",
    "hacked",
    "2 BTC",
]

INTERNAL_DOMAINS = [
    "@internal.com",
    "@mycompany.com",
]


def run_heuristics(subject: str, body: str, sender: str):

    content = f"{subject} {body}".lower()

    result = {
        "is_spam": False,
        "is_security": False,
        "is_internal": False,
        "urgency": "Low",
        "priority_score": 0,
    }

    # SPAM CHECK
    for keyword in SPAM_KEYWORDS:
        if keyword in content:
            result["is_spam"] = True
            result["priority_score"] = -1
            return result

    # SECURITY CHECK
    for keyword in SECURITY_KEYWORDS:
        if keyword.lower() in content:
            result["is_security"] = True
            result["urgency"] = "Critical"
            result["priority_score"] = 100

    # CRITICAL CHECK
    for keyword in CRITICAL_KEYWORDS:
        if keyword.lower() in content:
            result["urgency"] = "Critical"
            result["priority_score"] += 50

    # INTERNAL MAIL CHECK
    for domain in INTERNAL_DOMAINS:
        if domain in sender.lower():
            result["is_internal"] = True

    # MEDIUM PRIORITY DEFAULT
    if result["priority_score"] == 0:
        result["priority_score"] = 10
        result["urgency"] = "Medium"

    return result