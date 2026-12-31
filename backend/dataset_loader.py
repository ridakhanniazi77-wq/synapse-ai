
import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

PROBLEM_FILE = PROJECT_DIR / "data" / "mrta" / "problems" / "instance_001.json"
SOLUTION_FILE = PROJECT_DIR / "data" / "mrta" / "solutions" / "instance_001.json"


def load_dataset():

    with open(PROBLEM_FILE, "r") as file:
        problem = json.load(file)

    with open(SOLUTION_FILE, "r") as file:
        solution = json.load(file)

    print("\n===== SYNAPSE AI DATASET =====")

    print("Robots:", len(problem["R"]))
    print("Tasks:", solution["n_tasks"])
    print("Makespan:", solution["makespan"])

    print("\n===== ROBOT ALLOCATIONS =====")

    for robot, schedule in solution["robot_schedules"].items():

        tasks = [item["task"] for item in schedule]

        print(f"Robot {robot}: {tasks}")

    print("\nDataset loaded successfully!")


if __name__ == "__main__":
    load_dataset()
