
import pandas as pd

df = pd.read_csv("../data/classified_issues.csv")

print("===== CATEGORY EXAMPLES =====")

for category in df["task_type"].unique():

    print("\nCATEGORY:", category)

    samples = df[df["task_type"] == category].head(3)

    for _, row in samples.iterrows():
        print("-", row["problem_statement"][:350])
        print()
