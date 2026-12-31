
class PerformanceMonitor:

    def __init__(self, network, task_manager):
        self.network = network
        self.task_manager = task_manager

    def get_agent_metrics(self):

        total_agents = self.network.graph.number_of_nodes()

        active_agents = sum(
            1 for _, data in self.network.graph.nodes(data=True)
            if data["status"] == "active"
        )

        inactive_agents = total_agents - active_agents

        return {
            "total_agents": total_agents,
            "active_agents": active_agents,
            "inactive_agents": inactive_agents
        }

    def get_task_metrics(self):

        tasks = list(self.task_manager.tasks.values())

        total_tasks = len(tasks)

        reassigned = sum(
            1 for task in tasks
            if task["status"] == "reassigned"
        )

        waiting = sum(
            1 for task in tasks
            if task["status"] == "waiting"
        )

        assigned = sum(
            1 for task in tasks
            if task["status"] == "assigned"
        )

        return {
            "total_tasks": total_tasks,
            "reassigned_tasks": reassigned,
            "waiting_tasks": waiting,
            "assigned_tasks": assigned
        }

    def get_network_metrics(self):

        edges = list(
            self.network.graph.edges(data=True)
        )

        average_weight = (
            sum(data["weight"] for _, _, data in edges)
            / max(len(edges), 1)
        )

        return {
            "total_connections": len(edges),
            "average_weight": round(average_weight, 4)
        }

    def get_metrics(self):

        return {
            **self.get_agent_metrics(),
            **self.get_task_metrics(),
            **self.get_network_metrics()
        }

    def display_report(self):

        print("\n===== SYNAPSE AI PERFORMANCE REPORT =====")

        print("\nAGENT METRICS")

        for key, value in self.get_agent_metrics().items():
            print(f"{key}: {value}")

        print("\nTASK METRICS")

        for key, value in self.get_task_metrics().items():
            print(f"{key}: {value}")

        print("\nNETWORK METRICS")

        for key, value in self.get_network_metrics().items():
            print(f"{key}: {value}")


if __name__ == "__main__":

    from agents import create_default_agents
    from network import AgentNetwork
    from recovery import NetworkRecovery
    from task_manager import TaskManager

    registry = create_default_agents()

    network = AgentNetwork()
    network.create_network(registry.get_all_agents())

    recovery = NetworkRecovery(network)
    manager = TaskManager(network)

    task = manager.create_task(
        "Analyze incoming system data",
        2
    )

    recovery.deactivate_agent(2)
    manager.reassign_task(task["id"])

    monitor = PerformanceMonitor(network, manager)

    monitor.display_report()
