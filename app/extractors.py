import re

# -----------------------------
# VENDOR EXTRACTION
# -----------------------------
def extract_vendor(clean_text):
    t = clean_text.lower().strip()

    # Strong IBFT/Raast check → these have NO vendor
    if "ibft" in t or "raast" in t:
        return "Unknown"

    # --- CASE 1: "paid cash to vendor Shahid" or "to vendor Ali" ---
    match = re.search(r"(?:to vendor|vendor)\s+([a-zA-Z][a-zA-Z0-9\- ]+)", t)
    if match:
        return match.group(1).strip().title()

    # --- CASE 2: "paid to Shahid", "payment to Ali", "sent to Usman" ---
    match = re.search(r"(paid|payment|sent|gave)\s+to\s+([a-zA-Z][a-zA-Z0-9\- ]+)", t)
    if match:
        return match.group(2).strip().title()

    # --- CASE 3: Simple "to Shahid" but avoid BANK names ---
    match = re.search(r"\bto\s+([a-zA-Z][a-zA-Z0-9\- ]+)", t)
    if match:
        name = match.group(1).strip()
        bank_words = ["hbl", "mcb", "meezan", "ubl", "bank", "branch", "account"]
        if not any(b in name.lower() for b in bank_words):
            return name.title()

    # --- CASE 4: Merchant/store/shop ---
    match = re.search(r"(merchant|store|shop)\s+([a-zA-Z0-9\- ]+)", t)
    if match:
        return match.group(2).strip().title()

    # --- CASE 5: Famous brand names ---
    match = re.search(r"(kfc|mcdonalds|pizza hut|optp|jalebi|zong|easypaisa|jazzcash)", t)
    if match:
        return match.group(1).strip().title()

    return "Unknown"


# -----------------------------
# MAIN EXTRACTION FUNCTION
# -----------------------------
def extract_details(text):
    t = text.lower()

    # ----------------- CITY -----------------
    cities = ["karachi", "lahore", "islamabad", "rawalpindi", "multan", "peshawar", "quetta"]
    city = next((c for c in cities if c in t), "Not found")

    # ----------------- BRANCH -----------------
    branch_match = re.search(r"\bbranch\b[:\- ]*([a-zA-Z0-9 ]+)", t)
    if branch_match:
        branch = branch_match.group(1).strip().title()
    else:
        branch = city.title() if city != "Not found" else "Not found"

    # ----------------- PAYMENT METHOD -----------------
    if "ibft" in t:
        method = "IBFT"
    elif "atm" in t:
        method = "ATM"
    elif "pos" in t:
        method = "POS"
    elif "raast" in t:
        method = "RAAST"
    elif "jazzcash" in t or "jazz cash" in t:
        method = "JAZZCASH"
    elif "cash" in t:
        method = "CASH"
    else:
        method = "Unknown"

    # ----------------- AMOUNT (fixed) -----------------
    # Correct amount by picking the LAST number before pkr/rs
    amount_match = re.findall(r"(\d{2,8})(?=\s*(pkr|rs|rupees))", t)
    if amount_match:
        amount = amount_match[-1][0]   # last valid amount
    else:
        # fallback: last number in text
        fallback = re.findall(r"\b\d{2,8}\b", t)
        amount = fallback[-1] if fallback else "Not found"

    # ----------------- DATE -----------------
    
    date_match = re.search(r"\b(\d{2}[-/]\d{2}[-/]\d{4})\b", t) 
    date = date_match.group(1)  if date_match else "Not found"

 
    # ----------------- IBAN -----------------
    iban_regex = r"pk\d{2}[a-z]{4}\d{16}"
    ibans = re.findall(iban_regex, t)

    account_from = "Not found"
    account_to = "Not found"

    # Detect "from" & "to" IBAN
    from_match = re.search(r"from\s+(%s)" % iban_regex, t)
    to_match = re.search(r"to\s+(%s)" % iban_regex, t)

    if from_match:
        account_from = from_match.group(1).upper()
    if to_match:
        account_to = to_match.group(1).upper()

    # If IBANs exist but "from/to" not mentioned
    if account_from == "Not found" and len(ibans) >= 1:
        account_from = ibans[0].upper()
    if account_to == "Not found" and len(ibans) >= 2:
        account_to = ibans[1].upper()

    return {
        "city": city,
        "branch": branch,
        "payment_method": method,
        "amount": amount,
        "date": date,
        "account_from": account_from,
        "account_to": account_to,
        "vendor": extract_vendor(text)
    }
