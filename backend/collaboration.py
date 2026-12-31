
from communication import AgentCommunication
from validator import ResultValidator
from learning import AdaptiveLearning
from agent_executor import AgentExecutor
from repository_inspector import RepositoryInspector


class MultiAgentWorkflow:

    def __init__(self, network):

        self.network = network
        self.communication = AgentCommunication(network)
        self.validator = ResultValidator()

        self.learning = AdaptiveLearning(
            learning_rate=0.20
        )

        self.executor = AgentExecutor()
        self.inspector = RepositoryInspector()

        self.workflow_history = []

    def apply_adaptive_learning(self, reward, connections, apply_learning):

        updates = []

        if apply_learning:

            for source, target in connections:

                old_weight, new_weight = self.learning.train_connection(
                    self.network,
                    source,
                    target,
                    reward
                )

                updates.append({
                    "source": source,
                    "target": target,
                    "reward": reward,
                    "old_weight": old_weight,
                    "new_weight": new_weight,
                    "status": "updated"
                })

        return {
            "learning_rate": 0.20,
            "reward": reward,
            "learning_applied": apply_learning,
            "updated_connections": updates
        }

    def run_workflow(self, input_data, apply_learning=True):

        if isinstance(input_data, dict) and "repository_path" in input_data:

            return self.run_repository_workflow(
                input_data,
                apply_learning
            )

        return self.run_numerical_workflow(
            input_data,
            apply_learning
        )

    # ==========================================
    # NUMERICAL WORKFLOW
    # ==========================================

    def run_numerical_workflow(self, input_data, apply_learning=True):

        analysis_message = self.communication.send_message(
            1,
            2,
            {
                "task": "Analyze incoming system data",
                "input_data": input_data
            }
        )

        analysis_execution = self.communication.process_message(
            analysis_message["message_id"]
        )

        analysis_result = analysis_execution["execution_result"]

        reasoning_message = self.communication.send_message(
            2,
            3,
            {
                "task": "Reason about analysis results",
                "input_data": analysis_result
            }
        )

        reasoning_execution = self.communication.process_message(
            reasoning_message["message_id"]
        )

        reasoning_result = reasoning_execution["execution_result"]

        validation_message = self.communication.send_message(
            3,
            5,
            {
                "task": "Validate analysis result structure",
                "input_data": analysis_result
            }
        )

        validation_execution = self.communication.process_message(
            validation_message["message_id"]
        )

        validation_task = {
            "id": len(self.workflow_history),
            "description": "Validate reasoning decision",
            "assigned_agent": 3,
            "input_data": input_data,
            "status": "completed",
            "result": reasoning_result
        }

        final_validation = self.validator.validate_result(
            validation_task
        )

        reward = final_validation["reward"]

        connections = [(1, 2), (2, 3), (3, 5)]

        learning_result = self.apply_adaptive_learning(
            reward,
            connections,
            apply_learning
        )

        self.workflow_history.extend([
            analysis_execution,
            reasoning_execution,
            validation_execution
        ])

        return {
            "workflow_type": "numerical",
            "workflow_status": "completed",
            "analysis": analysis_result,
            "reasoning": reasoning_result,
            "validation_agent": validation_execution["execution_result"],
            "final_validation": final_validation,
            "adaptive_learning": learning_result,
            "communication_history": self.communication.get_message_history()
        }

    # ==========================================
    # SOFTWARE REPOSITORY WORKFLOW
    # ==========================================

    def run_repository_workflow(self, input_data, apply_learning=True):

        issue = input_data.get("issue_description", "")
        repository_path = input_data.get("repository_path", "")

        if not isinstance(issue, str) or not issue.strip():
            raise ValueError("Issue description is required.")

        if not isinstance(repository_path, str) or not repository_path.strip():
            raise ValueError("Repository path is required.")

        # STEP 1: INSPECT REPOSITORY

        repository = self.inspector.inspect_repository(
            repository_path
        )

        repository_context = {
            "repository_context": repository,
            "issue_description": issue
        }

        # STEP 2: AGENT 2 - ANALYSIS

        analysis_result = self.executor.execute(
            2,
            issue,
            repository_context
        )

        self.workflow_history.append({
            "agent": 2,
            "result": analysis_result
        })

        # STEP 3: AGENT 3 - REASONING

        reasoning_result = self.executor.reason_about_repository_issue(
            issue,
            analysis_result
        )

        self.workflow_history.append({
            "agent": 3,
            "result": reasoning_result
        })

        # STEP 4: AGENT 5 - VALIDATION

        validation_result = self.executor.validate_repository_analysis(
            analysis_result
        )

        self.workflow_history.append({
            "agent": 5,
            "result": validation_result
        })

        # STEP 5: FINAL VALIDATION

        reward = 1.0 if validation_result["valid"] else 0.0

        final_validation = {
            "valid": validation_result["valid"],
            "reward": reward,
            "message": validation_result["message"]
        }

        # STEP 6: ADAPTIVE LEARNING

        connections = [
            (1, 2),
            (2, 3),
            (3, 5)
        ]

        learning_result = self.apply_adaptive_learning(
            reward,
            connections,
            apply_learning
        )

        # STEP 7: RETURN RESULTS

        return {
            "workflow_type": "software_repository",
            "workflow_status": "completed",
            "repository": {
                "name": repository.get("repository"),
                "total_files": repository.get("total_files"),
                "total_lines": repository.get("total_lines"),
                "languages": repository.get("languages")
            },
            "analysis": analysis_result,
            "reasoning": reasoning_result,
            "validation_agent": validation_result,
            "final_validation": final_validation,
            "adaptive_learning": learning_result,
            "workflow_history": self.workflow_history
        }


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    from agents import create_default_agents
    from network import AgentNetwork

    registry = create_default_agents()

    network = AgentNetwork()
    network.create_network(registry.get_all_agents())

    workflow = MultiAgentWorkflow(network)

    print("\n===== NUMERICAL WORKFLOW =====")

    numerical_result = workflow.run_workflow(
        [45, 60, 75, 80, 90]
    )

    print("Analysis:", numerical_result["analysis"])
    print("Reasoning:", numerical_result["reasoning"])
    print("Validation:", numerical_result["final_validation"])

    print("\n===== SOFTWARE REPOSITORY WORKFLOW =====")

    software_result = workflow.run_workflow({
        "issue_description": (
            "The application crashes when an invalid "
            "configuration file is provided."
        ),
        "repository_path": (
            r"C:\Users\Rida\Desktop\SYNAPSE AI PROJECT"
        )
    })

    print("Repository:", software_result["repository"])
    print("Analysis:", software_result["analysis"])
    print("Reasoning:", software_result["reasoning"])
    print("Validation:", software_result["final_validation"])
    print("Learning:", software_result["adaptive_learning"])
