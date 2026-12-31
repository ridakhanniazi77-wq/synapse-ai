
import pandas as pd
from pathlib import Path

# Project locations
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR.parent / "data" / "swe_bench_verified.csv"
OUTPUT_DIR = BASE_DIR / "data"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load real SWE-bench issues
df = pd.read_csv(DATA_PATH)

# Select 100 real issues for initial human review
sample = df.sample(n=100, random_state=42).copy()

# Create annotation columns
sample["bug_fixing"] = ""
sample["feature_development"] = ""
sample["testing"] = ""
sample["refactoring"] = ""
sample["performance_optimization"] = ""

# Save annotation template
output_path = OUTPUT_DIR / "human_review_annotations.csv"

sample.to_csv(output_path, index=False)

print("===== SYNAPSE AI ANNOTATION PREPARATION =====")
print("Original dataset:", len(df))
print("Selected real issues:", len(sample))
print("Output file:", output_path)
print("\nAnnotation template created successfully!")
