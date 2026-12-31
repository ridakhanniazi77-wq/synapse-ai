
class AdaptiveLearning:

    def __init__(self, learning_rate=0.20):
        self.learning_rate = learning_rate

    def update_weight(self, old_weight, reward):

        if not 0 <= reward <= 1:
            raise ValueError("Reward must be between 0 and 1.")

        new_weight = old_weight + self.learning_rate * (
            reward - old_weight
        )

        return round(new_weight, 4)

    def train_connection(self, network, source, target, reward):

        if not network.graph.has_edge(source, target):
            raise ValueError("Connection does not exist.")

        old_weight = network.graph[source][target]["weight"]

        new_weight = self.update_weight(old_weight, reward)

        network.graph[source][target]["weight"] = new_weight

        return old_weight, new_weight


if __name__ == "__main__":

    from agents import create_default_agents
    from network import AgentNetwork

    registry = create_default_agents()

    network = AgentNetwork()
    network.create_network(registry.get_all_agents())

    learning = AdaptiveLearning(learning_rate=0.20)

    print("\n===== SYNAPSE AI ADAPTIVE LEARNING =====")

    old_weight, new_weight = learning.train_connection(
        network,
        1,
        2,
        0.0
    )

    print("Connection: Coordinator -> Analysis")
    print("Old weight:", old_weight)
    print("Reward:", 1.0)
    print("New weight:", new_weight)
