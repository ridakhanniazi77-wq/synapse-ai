
from agents import create_default_agents
from network import AgentNetwork
from collaboration import MultiAgentWorkflow


class NetworkExperiment:

    def __init__(self):
        self.fixed_network = None
        self.adaptive_network = None
        self.adaptive_workflow = None
        self.results = []

        self.workflow_connections = [
            (1, 2),
            (2, 3),
            (3, 5)
        ]

        self.reset_experiment()

    # Create a fresh network
    def create_network(self):

        registry = create_default_agents()

        network = AgentNetwork()

        network.create_network(
            registry.get_all_agents()
        )

        return network

    # Reset networks before every experiment
    def reset_experiment(self):

        self.fixed_network = self.create_network()
        self.adaptive_network = self.create_network()

        self.adaptive_workflow = MultiAgentWorkflow(
            self.adaptive_network
        )

        self.results = []

    # Calculate average connection weight
    def average_weight(self, network):

        weights = [
            data["weight"]
            for _, _, data in network.graph.edges(data=True)
        ]

        if not weights:
            return 0.0

        return sum(weights) / len(weights)

    # Run experiment with a configurable reward sequence
    def run_experiment(
        self,
        input_data,
        reward_scenarios=None
    ):

        # Use the default sequence if none is provided
        if reward_scenarios is None:
            reward_scenarios = [
                1.0,
                0.0,
                1.0,
                0.0,
                1.0
            ]

        # Validate reward sequence
        if not isinstance(reward_scenarios, list) or not reward_scenarios:
            raise ValueError(
                "Reward scenarios must be a non-empty list."
            )

        if any(
            reward not in (0, 0.0, 1, 1.0)
            for reward in reward_scenarios
        ):
            raise ValueError(
                "Each reward must be either 0 or 1."
            )

        # Start every experiment with fresh networks
        self.reset_experiment()

        for round_number, expected_reward in enumerate(
            reward_scenarios,
            start=1
        ):

            # Run workflow without automatic learning
            workflow_result = (
                self.adaptive_workflow.run_workflow(
                    input_data,
                    apply_learning=False
                )
            )

            reasoning_result = workflow_result["reasoning"]

            # Create controlled validation scenario
            if expected_reward == 1:

                validation_result = workflow_result[
                    "final_validation"
                ]

                scenario = "Correct decision"

            else:

                incorrect_reasoning = reasoning_result.copy()

                incorrect_reasoning["decision"] = "Incorrect"

                validation_task = {
                    "id": round_number,
                    "description": "Controlled failure test",
                    "assigned_agent": 3,
                    "input_data": input_data,
                    "status": "completed",
                    "result": incorrect_reasoning
                }

                validation_result = (
                    self.adaptive_workflow.validator.validate_result(
                        validation_task
                    )
                )

                scenario = "Incorrect decision"

            # Get reward from validator
            reward = validation_result["reward"]

            # Update adaptive network only
            weight_updates = []

            for source, target in self.workflow_connections:

                old_weight, new_weight = (
                    self.adaptive_workflow.learning.train_connection(
                        self.adaptive_network,
                        source,
                        target,
                        reward
                    )
                )

                weight_updates.append({
                    "source": source,
                    "target": target,
                    "old_weight": round(old_weight, 4),
                    "new_weight": round(new_weight, 4)
                })

            # Save round results
            self.results.append({

                "round": round_number,

                "scenario": scenario,

                "reward": reward,

                "workflow_status": (
                    workflow_result["workflow_status"]
                ),

                "fixed_average_weight": round(
                    self.average_weight(
                        self.fixed_network
                    ), 4
                ),

                "adaptive_average_weight": round(
                    self.average_weight(
                        self.adaptive_network
                    ), 4
                ),

                "weight_updates": weight_updates

            })

        return {

            "experiment": "Fixed vs Adaptive Network",

            "total_rounds": len(reward_scenarios),

            "reward_sequence": [
                item["reward"] for item in self.results
            ],

            "fixed_network": {
                "average_weight": round(
                    self.average_weight(
                        self.fixed_network
                    ), 4
                )
            },

            "adaptive_network": {
                "average_weight": round(
                    self.average_weight(
                        self.adaptive_network
                    ), 4
                )
            },

            "round_results": self.results

        }


# ==========================================
# RUN EXPERIMENT
# ==========================================

if __name__ == "__main__":

    experiment = NetworkExperiment()

    sample_data = [45, 60, 75, 80, 90]

    result = experiment.run_experiment(
        sample_data,
        reward_scenarios=[1, 0, 1, 0, 1]
    )

    print("\n===== SYNAPSE AI EXPERIMENT =====")

    print("\nExperiment:")
    print(result["experiment"])

    print("\nReward Sequence:")
    print(result["reward_sequence"])

    print("\nFixed Network:")
    print(result["fixed_network"])

    print("\nAdaptive Network:")
    print(result["adaptive_network"])

    print("\nRound-by-Round Results:")

    for item in result["round_results"]:

        print("\nRound:", item["round"])
        print("Scenario:", item["scenario"])
        print("Reward:", item["reward"])

        print(
            "Fixed Average:",
            item["fixed_average_weight"]
        )

        print(
            "Adaptive Average:",
            item["adaptive_average_weight"]
        )

        print("Connection Updates:")

        for update in item["weight_updates"]:
            print(update)
