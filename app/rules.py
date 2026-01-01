
import re

# Vendor patterns
VENDOR_PATTERNS = {
    "KFC": r"\bkfc\b",
    "McDonalds": r"\bmcdonald'?s\b",
    "Careem": r"\bcareem\b",
    "Uber": r"\buber\b",
    "Daraz": r"\bdaraz\.?pk\b",
    "Bykea": r"\bbykea\b",
    "K-Electric": r"\b(k-?electric|electricity)\b",
}

# Category rules
CATEGORY_RULES = {
    "Food": [r"\bkfc\b", r"\bmcdonald"],
    "Transport": [r"\bcareem\b", r"\buber\b", r"\bbykea\b"],
    "Shopping": [r"\bdaraz"],
    "Bank Transfer": [r"\bibft\b", r"\braast\b", r"\btransfer\b"],
    "ATM Withdrawal": [r"\batm\b"],
    "Utilities": [r"\belectric|gas bill|sui gas\b"],
}

def extract_vendor(text: str) -> str:
    for vendor, pattern in VENDOR_PATTERNS.items():
        if re.search(pattern, text, flags=re.I):
            return vendor
    return "Unknown"

def rule_based_category(text: str) -> str:
    for category, patterns in CATEGORY_RULES.items():
        for pattern in patterns:
            if re.search(pattern, text, flags=re.I):
                return category
    return "Other"