
import pandas as pd

df = pd.read_csv("../data/swe_bench_verified.csv")

print("===== DATASET ANALYSIS =====")

print("\nTotal issues:", len(df))

print("\n===== DIFFICULTY DISTRIBUTION =====")
print(df["difficulty"].value_counts())

print("\n===== TOP 10 REPOSITORIES =====")
print(df["repo"].value_counts().head(10))

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== ISSUE DESCRIPTION LENGTH =====")
df["description_length"] = (
    df["problem_statement"].fillna("").str.len()
)

print(df["description_length"].describe())
