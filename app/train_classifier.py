
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle
from app.preprocess import normalize_text

def train_model(dataset_path="dataset.csv"):
    print("[+] Loading dataset...")
    df = pd.read_csv(dataset_path)

    print("[+] Preprocessing...")
    df["clean"] = df["narration"].apply(normalize_text)

    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(df["clean"])
    y = df["category"]

    print("[+] Training classifier...")
    model = LogisticRegression()
    model.fit(X, y)

    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)

    with open("vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)

    print("[+] Training complete. Files saved: model.pkl, vectorizer.pkl")

if __name__ == "__main__":
    train_model()

