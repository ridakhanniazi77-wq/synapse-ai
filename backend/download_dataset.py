
from datasets import load_dataset
import pandas as pd
import os

print("Loading SWE-bench Verified...")

dataset = load_dataset(
    "princeton-nlp/SWE-bench_Verified",
    split="test"
)

df = dataset.to_pandas()

# Keep useful fields for our research
df = df[
    [
        "instance_id",
        "repo",
        "problem_statement",
        "patch",
        "test_patch",
        "difficulty"
    ]
]

# Create dataset folder
os.makedirs("../data", exist_ok=True)

# Save CSV
df.to_csv(
    "../data/swe_bench_verified.csv",
    index=False
)

print("\nDataset saved successfully!")
print("Records:", len(df))
print("Columns:", list(df.columns))

print("\n===== SAMPLE SOFTWARE ENGINEERING ISSUES =====")

for index in range(5):
    print(f"\nIssue {index + 1}")
    print("Repository:", df.iloc[index]["repo"])
    print("Difficulty:", df.iloc[index]["difficulty"])
    print("Problem:", df.iloc[index]["problem_statement"][:500])
    print("-" * 60)