
import pandas as pd
import random
import os

random.seed(42)

agents = {
    1: "Coordinator",
    2: "Analysis",
    3: "Reasoning",
    4: "Computation",
    5: "Validation",
    6: "Performance"
}

task_types = [
    "data_analysis",
    "logical_reasoning",
    "numerical_processing",
    "result_validation",
    "network_optimization",
    "task_orchestration"
]

records = []

for i in range(1000):

    task_type = random.choice(task_types)
    complexity = random.choice(["Low", "Medium", "High"])

    for agent_id, agent_name in agents.items():

        success_rate = random.uniform(0.60, 0.98)

        estimated_time = random.randint(2, 20)

        # Give agents different strengths for different tasks
        suitable = (
            (task_type == "data_analysis" and agent_id == 2) or
            (task_type == "logical_reasoning" and agent_id == 3) or
            (task_type == "numerical_processing" and agent_id == 4) or
            (task_type == "result_validation" and agent_id == 5) or
            (task_type == "network_optimization" and agent_id == 6) or
            (task_type == "task_orchestration" and agent_id == 1)
        )

        probability = success_rate if suitable else success_rate * 0.65

        success = int(random.random() < probability)

        execution_time = estimated_time + random.uniform(0, 10)

        if complexity == "High":
            execution_time *= 1.5
        elif complexity == "Low":
            execution_time *= 0.7

        records.append({
            "task_type": task_type,
            "complexity": complexity,
            "estimated_time": estimated_time,
            "agent_id": agent_id,
            "agent_name": agent_name,
            "previous_success_rate": round(success_rate, 2),
            "execution_time": round(execution_time, 2),
            "success": success
        })

df = pd.DataFrame(records)

os.makedirs("data", exist_ok=True)

df.to_csv("data/synapse_training_data.csv", index=False)

print("SYNAPSE AI DATASET GENERATED")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("\nFirst five records:")
print(df.head())
print("\nSuccess distribution:")
print(df["success"].value_counts())
print("\nDataset saved successfully!")
