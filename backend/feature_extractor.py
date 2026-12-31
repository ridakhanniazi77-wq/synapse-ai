
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Load real software engineering issues
df = pd.read_csv("../data/swe_bench_verified.csv")

# Extract problem descriptions
descriptions = df["problem_statement"].fillna("")

# Convert text into numerical features
vectorizer = TfidfVectorizer(
    max_features=1000,
    stop_words="english",
    ngram_range=(1, 2)
)

X = vectorizer.fit_transform(descriptions)

print("===== FEATURE EXTRACTION =====")
print("Total issues:", len(descriptions))
print("Feature matrix:", X.shape)
print("Vocabulary size:", len(vectorizer.vocabulary_))
print("Feature extraction successful!")
