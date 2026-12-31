
import pandas as pd
import numpy as np
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import classification_report


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "human_review_annotations_rebuilt.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)


# ==========================================
# 2. LOAD HUMAN-REVIEWED DATASET
# ==========================================

df = pd.read_csv(DATA_PATH)

LABEL_COLUMNS = [
    "bug_fixing",
    "feature_development",
    "testing",
    "refactoring",
    "performance_optimization"
]

print("===== SYNAPSE AI MODEL TRAINING =====")

print("Dataset records:", len(df))


# ==========================================
# 3. PREPARE INPUT TEXT
# ==========================================

X = df["problem_statement"].fillna("").astype(str)


# ==========================================
# 4. PREPARE LABELS
# ==========================================

y = df[LABEL_COLUMNS].fillna(0).astype(int)

if not y.isin([0, 1]).all().all():
    raise ValueError("Labels must contain only 0 and 1.")

print("\nLabel distribution:")
print(y.sum())


# ==========================================
# 5. SPLIT DATA
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# ==========================================
# 6. TF-IDF FEATURE EXTRACTION
# ==========================================

vectorizer = TfidfVectorizer(
    max_features=1000,
    stop_words="english",
    ngram_range=(1, 2)
)

X_train_vectorized = vectorizer.fit_transform(X_train)
X_test_vectorized = vectorizer.transform(X_test)


# ==========================================
# 7. TRAIN A MODEL FOR EACH CATEGORY
# ==========================================

models = {}
predictions = np.zeros(
    (len(X_test), len(LABEL_COLUMNS)),
    dtype=int
)

for index, label in enumerate(LABEL_COLUMNS):

    print(f"\nTraining category: {label}")

    target = y_train[label]

    # A category with only one class cannot train
    # a normal Logistic Regression classifier.
    if target.nunique() < 2:

        model = DummyClassifier(strategy="constant",
                                constant=int(target.iloc[0]))

        print("Using constant prediction:", int(target.iloc[0]))

    else:

        model = LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )

    model.fit(X_train_vectorized, target)

    models[label] = model

    predictions[:, index] = model.predict(X_test_vectorized)


# ==========================================
# 8. EVALUATE MODEL
# ==========================================

print("\n===== CLASSIFICATION REPORT =====")

print(
    classification_report(
        y_test,
        predictions,
        target_names=LABEL_COLUMNS,
        zero_division=0
    )
)


# ==========================================
# 9. SAVE MODEL FILES
# ==========================================

encoder = MultiLabelBinarizer(classes=LABEL_COLUMNS)
encoder.fit([[]])

joblib.dump(models, MODEL_DIR / "task_classifier.pkl")
joblib.dump(vectorizer, MODEL_DIR / "tfidf_vectorizer.pkl")
joblib.dump(encoder, MODEL_DIR / "label_encoder.pkl")


# ==========================================
# 10. CONFIRM SAVING
# ==========================================

print("\n===== MODEL SAVING =====")

print("Task classifier saved!")
print("TF-IDF vectorizer saved!")
print("Label encoder saved!")

print("\nModel directory:", MODEL_DIR)

print("\n===== TRAINING COMPLETED =====")
