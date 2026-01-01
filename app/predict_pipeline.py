import pickle
from app.preprocess import normalize_text
from app.rules import extract_vendor as rule_vendor, rule_based_category
from app.extractors import extract_details, extract_vendor  # <-- NEW IMPORT

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

def predict_transaction(narration: str):
    clean = normalize_text(narration)
    X = vectorizer.transform([clean])

    ml_category = model.predict(X)[0]

    # NEW vendor extractor
    vendor = extract_vendor(narration)

    # Rule-based category override
    rule_category = rule_based_category(clean)
    final_category = rule_category if vendor != "Unknown" else ml_category

    # Extract detailed fields
    extracted = extract_details(narration)

    return {
        "vendor": vendor,
        "category": final_category,
        "clean_text": clean,
        "extracted": extracted
    }
