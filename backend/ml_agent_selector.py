
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


class MLAgentSelector:

    def __init__(self):

        self.model = RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )

        self.task_types = [
            "analysis",
            "reasoning",
            "computation",
            "validation",
            "monitoring"
        ]

        self.agent_ids = [2, 3, 4, 5, 6]

        self.model_trained = False

    def train(self):

        records = []

        # Clearly simulated training examples
        for task_index, task_type in enumerate(self.task_types):

            for agent_index, agent_id in enumerate(self.agent_ids):

                for complexity in range(1, 11):

                    suitable = int(task_index == agent_index)

                    records.append({
                        "task_code": task_index,
                        "agent_code": agent_index,
                        "complexity": complexity,
                        "suitable": suitable
                    })

        data = pd.DataFrame(records)

        X = data[[
            "task_code",
            "agent_code",
            "complexity"
        ]]

        y = data["suitable"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.20,
            random_state=42,
            stratify=y
        )

        self.model.fit(X_train, y_train)

        predictions = self.model.predict(X_test)

        self.model_trained = True

        return accuracy_score(y_test, predictions)

    def select_agent(self, task_type, complexity=1):

        if not self.model_trained:
            raise ValueError("Train the model first.")

        if task_type not in self.task_types:
            raise ValueError("Unknown task type.")

        task_code = self.task_types.index(task_type)

        candidates = []

        for agent_index, agent_id in enumerate(self.agent_ids):

            features = pd.DataFrame([{
                "task_code": task_code,
                "agent_code": agent_index,
                "complexity": complexity
            }])

            score = self.model.predict_proba(features)[0][1]

            candidates.append((agent_id, score))

        return max(candidates, key=lambda item: item[1])


if __name__ == "__main__":

    selector = MLAgentSelector()

    accuracy = selector.train()

    print("\n===== SYNAPSE AI ML AGENT SELECTOR =====")
    print("Model accuracy:", round(accuracy * 100, 2), "%")

    for task_type in selector.task_types:

        agent, score = selector.select_agent(task_type)

        print(
            f"{task_type} -> Agent {agent} "
            f"| Suitability: {score:.2f}"
        )
