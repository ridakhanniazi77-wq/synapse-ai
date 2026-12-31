from pathlib import Path

import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


# ==========================================
# PATHS
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "data" / "human_review_annotations_rebuilt.csv"
MODEL_DIR = PROJECT_DIR / "backend" / "models"
MODEL_FILE = MODEL_DIR / "software_issue_classifier.joblib"


# ==========================================
# LOAD HUMAN-REVIEWED DATA
# ==========================================

def load_training_data():

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Training dataset not found: {DATA_FILE}"
        )

    df = pd.read_csv(DATA_FILE)

    required_columns = [
        "problem_statement",
        "bug_fixing",
        "feature_development",
        "testing",
        "refactoring",
        "performance_optimization"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    label_columns = required_columns[1:]

    df["problem_statement"] = (
        df["problem_statement"].fillna("").astype(str)
    )

    # Use only records with exactly one reviewed label.
    # Currently, only bug fixing and feature development
    # have enough examples for this initial model.

    single_label = df[label_columns].sum(axis=1) == 1

    usable = df[
        single_label
        & (
            (df["bug_fixing"] == 1)
            | (df["feature_development"] == 1)
        )
    ].copy()

    usable = usable[
        usable["problem_statement"].str.strip() != ""
    ]

    usable["task_type"] = usable.apply(
        lambda row: (
            "bug_fixing"
            if row["bug_fixing"] == 1
            else "feature_development"
        ),
        axis=1
    )

    if usable["task_type"].value_counts().min() < 2:
        raise ValueError(
            "Not enough examples in each category."
        )

    return usable


# ==========================================
# TRAIN MODEL
# ==========================================

def train():

    df = load_training_data()

    X = df["problem_statement"]
    y = df["task_type"]

    print("===== SYNAPSE AI ISSUE CLASSIFIER =====")
    print("Usable reviewed records:", len(df))

    print("\nTraining category counts:")
    print(y.value_counts())

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                max_features=3000,
                stop_words="english",
                ngram_range=(1, 2),
                sublinear_tf=True
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=2000,
                class_weight="balanced",
                random_state=42
            )
        )
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nTraining records:", len(X_train))
    print("Testing records:", len(X_test))

    print("\nAccuracy:", round(
        accuracy_score(y_test, predictions), 4
    ))

    print("Macro F1:", round(
        f1_score(y_test, predictions, average="macro"), 4
    ))

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    # Save the complete pipeline.
    # This includes both TF-IDF and Logistic Regression.

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, MODEL_FILE)

    print("\nModel saved successfully:")
    print(MODEL_FILE)

    print("\nSupported categories:")
    print(list(model.classes_))


if __name__ == "__main__":
    train()