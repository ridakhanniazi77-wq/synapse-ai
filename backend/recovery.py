
class NetworkRecovery:

    def reactivate_agent(self, agent_id):

        if agent_id not in self.network.graph:
            raise ValueError("Agent does not exist.")

        self.network.graph.nodes[agent_id]["status"] = "active"

        print(f"\nAgent {agent_id} reactivated.")

    def __init__(self, network):
        self.network = network

    def deactivate_agent(self, agent_id):

        if agent_id not in self.network.graph:
            raise ValueError("Agent does not exist.")

        self.network.graph.nodes[agent_id]["status"] = "inactive"

        print(f"\nAgent {agent_id} deactivated.")

    def get_active_agents(self):

        active_agents = []

        for agent_id, data in self.network.graph.nodes(data=True):

            if data["status"] == "active":
                active_agents.append(data["name"])

        return active_agents

    def find_available_connections(self, agent_id):

        if agent_id not in self.network.graph:
            raise ValueError("Agent does not exist.")

        connections = []

        for source, target in self.network.graph.edges():

            if source == agent_id or target == agent_id:

                other_agent = target if source == agent_id else source

                if self.network.graph.nodes[other_agent]["status"] == "active":
                    connections.append(other_agent)

        return connections

    def display_status(self):

        print("\n===== SYNAPSE AI RECOVERY STATUS =====")

        for agent_id, data in self.network.graph.nodes(data=True):

            print(
                f"{data['name']} | Status: {data['status']}"
            )


if __name__ == "__main__":

    from agents import create_default_agents
    from network import AgentNetwork

    registry = create_default_agents()

    network = AgentNetwork()
    network.create_network(registry.get_all_agents())

    recovery = NetworkRecovery(network)

    recovery.deactivate_agent(2)

    recovery.display_status()

    print("\nActive agents:")
    print(recovery.get_active_agents())

    print("\nAvailable connections for failed agent:")
    print(recovery.find_available_connections(2))
