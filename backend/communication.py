
from agent_executor import AgentExecutor


class AgentCommunication:

    def __init__(self, network):

        self.network = network
        self.executor = AgentExecutor()
        self.message_history = []
        self.next_message_id = 1

    # Send a message between connected agents
    def send_message(self, source, target, message):

        graph = self.network.graph

        if source not in graph or target not in graph:
            raise ValueError("Agent does not exist.")

        if graph.nodes[source]["status"] != "active":
            raise ValueError("Sender agent is inactive.")

        if graph.nodes[target]["status"] != "active":
            raise ValueError("Receiver agent is inactive.")

        if not graph.has_edge(source, target):
            raise ValueError("No direct communication connection exists.")

        if not isinstance(message, dict) or not message:
            raise ValueError("Message must be a non-empty dictionary.")

        record = {
            "message_id": self.next_message_id,
            "source": source,
            "target": target,
            "message": message,
            "connection_weight": graph[source][target]["weight"],
            "status": "delivered",
            "execution_result": None
        }

        self.message_history.append(record)
        self.next_message_id += 1

        return record

    # Automatically process a received message
    def process_message(self, message_id):

        record = next(
            (
                item for item in self.message_history
                if item["message_id"] == message_id
            ),
            None
        )

        if record is None:
            raise ValueError("Message does not exist.")

        if record["status"] != "delivered":
            raise ValueError("Message cannot be processed again.")

        target = record["target"]

        if self.network.graph.nodes[target]["status"] != "active":
            raise ValueError("Receiver agent is inactive.")

        message = record["message"]

        if "task" not in message or "input_data" not in message:
            raise ValueError(
                "Message must contain task and input_data."
            )

        try:

            record["status"] = "processing"

            result = self.executor.execute(
                target,
                message["task"],
                message["input_data"]
            )

            record["execution_result"] = result
            record["status"] = "processed"

            agent = self.network.graph.nodes[target]
            agent["tasks_completed"] = (
                agent.get("tasks_completed", 0) + 1
            )

            return {
                "message_id": message_id,
                "receiver": target,
                "status": "processed",
                "execution_result": result
            }

        except Exception as error:

            record["status"] = "failed"
            record["error"] = str(error)

            raise

    # Retrieve communication history
    def get_message_history(self):

        return self.message_history


if __name__ == "__main__":

    from agents import create_default_agents
    from network import AgentNetwork

    registry = create_default_agents()

    network = AgentNetwork()
    network.create_network(registry.get_all_agents())

    communication = AgentCommunication(network)

    # Step 1: Agent 1 sends a message to Agent 2
    sent = communication.send_message(
        1,
        2,
        {
            "task": "Analyze incoming system data",
            "input_data": [45, 60, 75, 80, 90]
        }
    )

    print("\n===== MESSAGE DELIVERY =====")
    print(sent)

    # Step 2: Agent 2 processes the message
    result = communication.process_message(
        sent["message_id"]
    )

    print("\n===== AUTOMATIC AGENT PROCESSING =====")
    print(result)

    # Step 3: Display communication history
    print("\n===== FINAL MESSAGE HISTORY =====")
    print(communication.get_message_history())
