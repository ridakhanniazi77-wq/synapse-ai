
import networkx as nx


class AgentNetwork:

    def __init__(self):
        self.graph = nx.DiGraph()

    def create_network(self, agents):

        for agent in agents:
            self.graph.add_node(
                agent.agent_id,
                name=agent.name,
                role=agent.role,
                status=agent.status
            )

        connections = [
            (1, 2, 0.80),
            (1, 3, 0.75),
            (1, 4, 0.70),
            (2, 3, 0.85),
            (2, 5, 0.80),
            (3, 4, 0.75),
            (3, 5, 0.90),
            (4, 5, 0.85),
            (5, 6, 0.80),
            (6, 1, 0.70)
        ]

        for source, target, weight in connections:
            self.graph.add_edge(
                source,
                target,
                weight=weight
            )

    def get_network_status(self):

        agents = [
            {
                "id": node,
                **data
            }
            for node, data in self.graph.nodes(data=True)
        ]

        return {
            "agents": agents,
            "total_agents": self.graph.number_of_nodes(),
            "active_agents": sum(
                1 for agent in agents
                if agent["status"] == "active"
            ),
            "inactive_agents": sum(
                1 for agent in agents
                if agent["status"] != "active"
            )
        }

    def display_network(self):

        print("\n===== SYNAPSE AI COMMUNICATION NETWORK =====")

        print("\nTotal agents:", self.graph.number_of_nodes())
        print("Total connections:", self.graph.number_of_edges())

        print("\nCONNECTIONS:")

        for source, target, data in self.graph.edges(data=True):

            source_name = self.graph.nodes[source]["name"]
            target_name = self.graph.nodes[target]["name"]

            print(
                f"{source_name} -> {target_name} "
                f"| Weight: {data['weight']}"
            )


if __name__ == "__main__":

    from agents import create_default_agents

    registry = create_default_agents()

    network = AgentNetwork()

    network.create_network(registry.get_all_agents())

    network.display_network()
