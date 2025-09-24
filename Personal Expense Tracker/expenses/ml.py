from __future__ import annotations
import pickle
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from .models import Transaction, Category

MODEL_DIR = Path(".ml")
MODEL_DIR.mkdir(exist_ok=True)
MODEL_PATH = MODEL_DIR / "model.pkl"
VECT_PATH = MODEL_DIR / "vectorizer.pkl"

def _keyword_fallback(desc: str):
    desc_l = (desc or "").lower()
    for cat in Category.objects.all():
        keys = [k.strip().lower() for k in (cat.keywords or "").split(",") if k.strip()]
        if any(k in desc_l for k in keys):
            return cat
    return None

def predict_category(description: str):
    if MODEL_PATH.exists() and VECT_PATH.exists():
        try:
            vect: TfidfVectorizer = pickle.loads(VECT_PATH.read_bytes())
            clf: LogisticRegression = pickle.loads(MODEL_PATH.read_bytes())
            X = vect.transform([description or ""])
            pid = clf.predict(X)[0]
            return Category.objects.filter(id=int(pid)).first()
        except Exception:
            pass
    return _keyword_fallback(description)

def train_from_transactions(min_per_class: int = 5):
    qs = Transaction.objects.exclude(category=None).select_related("category")
    if not qs.exists():
        return (0, 0)
    rows = [{"text": t.description or "", "label": t.category.id} for t in qs if t.category]
    import pandas as pd
    df = pd.DataFrame(rows)
    if df.empty:
        return (0, 0)
    counts = df["label"].value_counts()
    keep = counts[counts >= min_per_class].index
    df = df[df["label"].isin(keep)]
    if df.empty:
        return (0, 0)
    vect = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
    X = vect.fit_transform(df["text"].fillna(""))
    y = df["label"].astype(int)
    clf = LogisticRegression(max_iter=200)
    clf.fit(X, y)
    VECT_PATH.write_bytes(pickle.dumps(vect))
    MODEL_PATH.write_bytes(pickle.dumps(clf))
    return (len(df), len(keep))
