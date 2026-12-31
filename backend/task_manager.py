
from agent_executor import AgentExecutor
from task_classifier import SoftwareIssueClassifier


class TaskManager:

    def __init__(self, network):
        self.network = network
        self.executor = AgentExecutor()
        self.classifier = SoftwareIssueClassifier()

        self.tasks = {}
        self.next_task_id = 1

        self.category_agents = {
            "bug_fixing": [2, 3, 5],
            "feature_development": [3, 2, 5]
        }

    def select_best_agent(self, description):

        prediction = self.classifier.predict_task(description)

        category = prediction["predicted_category"]

        if prediction["needs_review"]:
            return {
                "prediction": prediction,
                "selected_agent": None,
                "selection_status": "needs_review",
                "scores": {}
            }

        candidates = self.category_agents.get(category, [])

        scores = {}

        for agent_id in candidates:

            if agent_id not in self.network.graph:
                continue

            agent = self.network.graph.nodes[agent_id]

            if agent.get("status") != "active":
                continue

            role_score = self.calculate_role_score(
                description, agent_id
            )

            connection_score = self.calculate_connection_score(
                1, agent_id
            )

            score = (
                0.6 * role_score +
                0.4 * connection_score
            )

            scores[agent_id] = round(score, 4)

        if not scores:
            return {
                "prediction": prediction,
                "selected_agent": None,
                "selection_status": "no_active_candidate",
                "scores": {}
            }

        best_agent = max(
            scores,
            key=lambda agent_id: (scores[agent_id], -agent_id)
        )

        return {
            "prediction": prediction,
            "selected_agent": best_agent,
            "selection_status": "selected",
            "scores": scores
        }

    def create_automatic_task(self, description, input_data=None):

        selection = self.select_best_agent(description)

        if selection["selected_agent"] is None:
            raise ValueError(
                "Automatic selection could not select an agent: "
                + selection["selection_status"]
            )

        task = self.create_task(
            description,
            selection["selected_agent"],
            input_data
        )

        task["classification"] = selection["prediction"]
        task["selection_scores"] = selection["scores"]
        task["assignment_method"] = "automatic"

        return task

    def create_task(self, description, assigned_agent, input_data=None):

        if assigned_agent not in self.network.graph:
            raise ValueError("Agent does not exist.")

        if self.network.graph.nodes[assigned_agent]["status"] != "active":
            raise ValueError("Cannot assign task to inactive agent.")

        task = {
            "id": self.next_task_id,
            "description": description,
            "assigned_agent": assigned_agent,
            "input_data": input_data,
            "status": "assigned",
            "history": [],
            "result": None,
            "validation": None
        }

        self.tasks[self.next_task_id] = task
        self.next_task_id += 1

        return task

    def execute_task(self, task_id):

        if task_id not in self.tasks:
            raise ValueError("Task does not exist.")

        task = self.tasks[task_id]
        agent_id = task["assigned_agent"]

        if self.network.graph.nodes[agent_id]["status"] != "active":
            raise ValueError("Assigned agent is inactive.")

        if task["status"] not in ["assigned", "reassigned"]:
            raise ValueError("Task cannot be executed in its current state.")

        result = self.executor.execute(
            agent_id,
            task["description"],
            task["input_data"]
        )

        task["result"] = result
        task["status"] = "completed"

        agent = self.network.graph.nodes[agent_id]

        agent["tasks_completed"] = agent.get("tasks_completed", 0) + 1

        return result

    def calculate_role_score(self, description, agent_id):

        description = description.lower()

        role_keywords = {
            1: ["coordinate", "organize", "manage", "assign", "orchestrate"],
            2: ["analyze", "analysis", "pattern", "data", "examine", "bug", "crash", "error", "issue"],
            3: ["reason", "logic", "decision", "evaluate", "solve", "feature", "implement", "function"],
            4: ["calculate", "computation", "numerical", "math", "compute"],
            5: ["validate", "verify", "check", "accuracy", "test", "testing"],
            6: ["performance", "optimize", "network", "efficiency", "monitor"]
        }

        keywords = role_keywords.get(agent_id, [])

        if any(word in description for word in keywords):
            return 1.0

        return 0.5

    def calculate_connection_score(self, old_agent, candidate):

        graph = self.network.graph

        edge_data = graph.get_edge_data(old_agent, candidate)

        if edge_data is None:
            edge_data = graph.get_edge_data(candidate, old_agent)

        if edge_data is None:
            return 0.0

        return edge_data.get("weight", 0.0)

    def calculate_suitability_score(
        self, description, old_agent, candidate
    ):

        role_score = self.calculate_role_score(
            description, candidate
        )

        connection_score = self.calculate_connection_score(
            old_agent, candidate
        )

        return (
            0.6 * role_score +
            0.4 * connection_score
        )

    def reassign_task(self, task_id):

        if task_id not in self.tasks:
            raise ValueError("Task does not exist.")

        task = self.tasks[task_id]
        old_agent = task["assigned_agent"]

        if self.network.graph.nodes[old_agent]["status"] == "active":
            return "Original agent is still active."

        candidates = []

        for source, target in self.network.graph.edges():

            if source == old_agent:
                candidates.append(target)

            elif target == old_agent:
                candidates.append(source)

        candidates = list(dict.fromkeys(candidates))

        suitable_agents = []

        for agent_id in candidates:

            if self.network.graph.nodes[agent_id]["status"] == "active":

                score = self.calculate_suitability_score(
                    task["description"],
                    old_agent,
                    agent_id
                )

                suitable_agents.append((agent_id, score))

        if suitable_agents:

            suitable_agents.sort(
                key=lambda item: (-item[1], item[0])
            )

            best_agent = suitable_agents[0][0]

            task["history"].append(old_agent)
            task["assigned_agent"] = best_agent
            task["status"] = "reassigned"

            return (
                f"Task {task_id} reassigned from "
                f"Agent {old_agent} to Agent {best_agent}."
            )

        task["status"] = "waiting"

        return "No active alternative agent available."

    def display_tasks(self):

        print("\n===== SYNAPSE AI TASK MANAGER =====")

        for task in self.tasks.values():

            print("\nTask ID:", task["id"])
            print("Description:", task["description"])
            print("Assigned Agent:", task["assigned_agent"])
            print("Input Data:", task["input_data"])
            print("Status:", task["status"])
            print("Result:", task["result"])
            print("Validation:", task["validation"])
            print("Classification:", task.get("classification"))
            print("Selection Scores:", task.get("selection_scores"))
            print("Assignment Method:", task.get("assignment_method"))
            print("Reassignment History:", task["history"])


if __name__ == "__main__":

    from agents import create_default_agents
    from network import AgentNetwork

    registry = create_default_agents()

    network = AgentNetwork()
    network.create_network(registry.get_all_agents())

    manager = TaskManager(network)

    description = (
        "The application crashes when an invalid "
        "configuration file is provided."
    )

    task = manager.create_automatic_task(description)

    print("\n===== AUTOMATIC AGENT SELECTION =====")
    print("Classification:", task["classification"])
    print("Selected Agent:", task["assigned_agent"])
    print("Selection Scores:", task["selection_scores"])

    result = manager.execute_task(task["id"])

    print("\nAgent Execution Result:", result)

    manager.display_tasks()
