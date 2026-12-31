
from dataclasses import dataclass


@dataclass
class Agent:
    agent_id: int
    name: str
    role: str
    description: str
    status: str = "active"
    tasks_completed: int = 0


class AgentRegistry:

    def __init__(self):
        self.agents = {}

    def register_agent(self, agent):
        self.agents[agent.agent_id] = agent

    def get_agent(self, agent_id):
        return self.agents.get(agent_id)

    def get_all_agents(self):
        return list(self.agents.values())

    def display_agents(self):
        print("\n===== SYNAPSE AI AGENT REGISTRY =====")

        for agent in self.agents.values():
            print(f"\nID: {agent.agent_id}")
            print(f"Name: {agent.name}")
            print(f"Role: {agent.role}")
            print(f"Status: {agent.status}")


def create_default_agents():

    registry = AgentRegistry()

    agents = [
        Agent(1, "Coordinator", "Task Orchestration",
              "Distributes tasks among agents."),

        Agent(2, "Analysis", "Pattern Analysis",
              "Analyzes incoming information."),

        Agent(3, "Reasoning", "Logical Reasoning",
              "Evaluates possible solutions."),

        Agent(4, "Computation", "Numerical Processing",
              "Performs computational operations."),

        Agent(5, "Validation", "Result Verification",
              "Checks the correctness of results."),

        Agent(6, "Performance", "Network Optimization",
              "Monitors network performance.")
    ]

    for agent in agents:
        registry.register_agent(agent)

    return registry


if __name__ == "__main__":

    system = create_default_agents()

    system.display_agents()

    print("\nTotal registered agents:",
          len(system.get_all_agents()))
