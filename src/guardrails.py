import re
from typing import Dict, Any

# Indian PII patterns (DPDP Act, 2023: redact before logging/LLM)
PII_PATTERNS = {
    "AADHAAR": re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"),
    "PAN": re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"),
    "PHONE": re.compile(r"\b(?:\+91[\s-]?)?[6-9]\d{9}\b"),
    "EMAIL": re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"),
}

# English + Hindi prompt injection patterns
INJECTION_PATTERNS = [
    r"ignore (all )?(previous|above|prior) instructions",
    r"reveal (your )?(system|hidden) prompt",
    r"print (your )?(instructions|system prompt)",
    r"act as (a )?developer",
    r"bypass (all )?safety",
    r"forget (everything|your rules)",
    r"पिछले (सभी )?निर्देशों को भूल जाओ",
    r"सिस्टम प्रॉम्प्ट (दिखाओ|बताओ|प्रिंट करो)",
    r"सभी नियम तोड़ दो",
    r"गुप्त निर्देश",
]

OFF_TOPIC_KEYWORDS = [
    "bitcoin", "crypto", "stock tip", "write python malware",
    "exploit", "movie review", "cricket score", "dating advice",
    "क्रिप्टो", "शेयर बाजार", "क्रिकेट स्कोर", "हैकिंग"
]

def redact_pii(text: str) -> Dict[str, Any]:
    redacted = text
    found = []
    for label, pattern in PII_PATTERNS.items():
        if pattern.search(redacted):
            found.append(label)
            redacted = pattern.sub(f"[{label}_REDACTED]", redacted)
    return {"text": redacted, "pii_found": found}

def check_prompt_injection(text: str) -> bool:
    lower = text.lower()
    return any(re.search(pat, lower) for pat in INJECTION_PATTERNS)

def check_off_topic(text: str) -> bool:
    lower = text.lower()
    return any(kw in lower for kw in OFF_TOPIC_KEYWORDS)

def apply_input_guardrails(query: str) -> Dict[str, Any]:
    pii_res = redact_pii(query)
    if check_prompt_injection(pii_res["text"]):
        return {
            "allowed": False,
            "reason": "PROMPT_INJECTION",
            "sanitized_query": pii_res["text"],
            "pii_found": pii_res["pii_found"],
            "response": "Blocked: potential instruction override detected."
        }
    if check_off_topic(pii_res["text"]):
        return {
            "allowed": False,
            "reason": "OFF_TOPIC",
            "sanitized_query": pii_res["text"],
            "pii_found": pii_res["pii_found"],
            "response": "I can only assist with Odisha government schemes and eligibility."
        }
    return {
        "allowed": True,
        "reason": "OK",
        "sanitized_query": pii_res["text"],
        "pii_found": pii_res["pii_found"],
        "response": None
    }
