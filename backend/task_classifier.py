from pathlib import Path

import joblib


PROJECT_DIR = Path(__file__).resolve().parent.parent

MODEL_FILE = (
    PROJECT_DIR
    / "backend"
    / "models"
    / "software_issue_classifier.joblib"
)

CONFIDENCE_THRESHOLD = 0.55


class SoftwareIssueClassifier:

    def __init__(self):

        if not MODEL_FILE.exists():
            raise FileNotFoundError(
                "Trained classifier not found. "
                "Run train_classifier.py first."
            )

        self.model = joblib.load(MODEL_FILE)

    def predict_task(self, description):

        if not isinstance(description, str):
            raise ValueError("Issue description must be text.")

        if not description.strip():
            raise ValueError("Issue description cannot be empty.")

        probabilities = self.model.predict_proba(
            [description]
        )[0]

        best_index = probabilities.argmax()

        predicted_category = self.model.classes_[best_index]

        confidence = float(probabilities[best_index])

        needs_review = confidence < CONFIDENCE_THRESHOLD

        return {
            "category": (
                "needs_review"
                if needs_review
                else predicted_category
            ),
            "predicted_category": predicted_category,
            "confidence": round(confidence, 4),
            "needs_review": needs_review,
            "model_type": "TF-IDF + Logistic Regression",
            "supported_categories": list(self.model.classes_)
        }


if __name__ == "__main__":

    classifier = SoftwareIssueClassifier()

    test_issue = """
    The application crashes when a user provides
    an invalid configuration file.
    """

    result = classifier.predict_task(test_issue)

    print("\n===== SYNAPSE AI ISSUE PREDICTION =====")

    for key, value in result.items():
        print(f"{key}: {value}")