from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from agents import create_default_agents
from network import AgentNetwork
from learning import AdaptiveLearning
from recovery import NetworkRecovery
from task_manager import TaskManager
from monitor import PerformanceMonitor
from validator import ResultValidator
from communication import AgentCommunication
from collaboration import MultiAgentWorkflow
from experiment import NetworkExperiment
from task_classifier import SoftwareIssueClassifier
from repository_inspector import RepositoryInspector


# ==========================================
# SYNAPSE AI APPLICATION
# ==========================================

app = FastAPI(
    title="Synapse AI API",
    description="Adaptive Multi-Agent Software Intelligence System",
    version="3.2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ==========================================
# INITIALIZE SYSTEM COMPONENTS
# ==========================================

registry = create_default_agents()

network = AgentNetwork()
network.create_network(registry.get_all_agents())

learning = AdaptiveLearning(learning_rate=0.20)

recovery = NetworkRecovery(network)

task_manager = TaskManager(network)

validator = ResultValidator()

monitor = PerformanceMonitor(network, task_manager)

communication = AgentCommunication(network)

collaboration = MultiAgentWorkflow(network)

issue_classifier = SoftwareIssueClassifier()

repository_inspector = RepositoryInspector()

experiment_history = []


# ==========================================
# REQUEST MODELS
# ==========================================

class TaskRequest(BaseModel):
    description: str
    assigned_agent: int
    input_data: Any = None


class AutomaticTaskRequest(BaseModel):
    description: str
    input_data: Any = None


class MessageRequest(BaseModel):
    source: int
    target: int
    message: dict


class CollaborationRequest(BaseModel):
    input_data: list


class ExperimentRequest(BaseModel):
    input_data: list[float]
    reward_scenarios: list[float] = Field(
        default_factory=lambda: [1, 0, 1, 0, 1]
    )


class IssueClassificationRequest(BaseModel):
    description: str


class RepositoryInspectionRequest(BaseModel):
    repository_path: str


class RepositoryTaskRequest(BaseModel):
    description: str
    repository_path: str


# ==========================================
# HOME
# ==========================================

@app.get("/")
def home():

    return {
        "system": "Synapse AI",
        "status": "running",
        "version": "3.2.0",
        "ml_classifier": "loaded",
        "automatic_agent_selection": "enabled",
        "repository_inspection": "enabled",
        "repository_aware_tasks": "enabled"
    }


# ==========================================
# SOFTWARE ISSUE CLASSIFICATION
# ==========================================

@app.post("/classify")
def classify_software_issue(request: IssueClassificationRequest):

    try:

        result = issue_classifier.predict_task(
            request.description
        )

        return {
            "status": "success",
            "issue_description": request.description,
            "classification": result
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================
# AGENT MANAGEMENT
# ==========================================

@app.get("/agents")
def get_agents():

    return network.get_network_status()


@app.post("/agents/{agent_id}/deactivate")
def deactivate_agent(agent_id: int):

    try:

        recovery.deactivate_agent(agent_id)

        return {
            "agent_id": agent_id,
            "status": "inactive"
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.get("/recovery/active-agents")
def get_active_agents():

    return {
        "active_agents": recovery.get_active_agents()
    }


@app.get("/recovery/connections/{agent_id}")
def get_recovery_connections(agent_id: int):

    try:

        connections = recovery.find_available_connections(agent_id)

        return {
            "agent_id": agent_id,
            "available_connections": connections,
            "total_connections": len(connections)
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.post("/agents/{agent_id}/reactivate")
def reactivate_agent(agent_id: int):

    try:

        recovery.reactivate_agent(agent_id)

        return {
            "agent_id": agent_id,
            "status": "active"
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================
# NETWORK INFORMATION
# ==========================================

@app.get("/network")
def get_network():

    graph = network.graph

    return {
        "nodes": [
            {
                "id": node,
                **graph.nodes[node]
            }
            for node in graph.nodes
        ],

        "edges": [
            {
                "source": source,
                "target": target,
                **data
            }
            for source, target, data in graph.edges(data=True)
        ],

        "total_nodes": graph.number_of_nodes(),
        "total_edges": graph.number_of_edges()
    }


# ==========================================
# PERFORMANCE MONITORING
# ==========================================

@app.get("/metrics")
def get_metrics():

    return monitor.get_metrics()


# ==========================================
# ADAPTIVE LEARNING
# ==========================================

@app.post("/learn/{source}/{target}")
def update_learning(
    source: int,
    target: int,
    reward: float = Query(..., ge=0, le=1)
):

    try:

        old_weight, new_weight = learning.train_connection(
            network,
            source,
            target,
            reward
        )

        return {
            "source": source,
            "target": target,
            "old_weight": old_weight,
            "new_weight": new_weight,
            "reward": reward
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================
# TASK MANAGEMENT
# ==========================================

@app.post("/tasks/automatic")
def create_automatic_task(request: AutomaticTaskRequest):

    try:

        task = task_manager.create_automatic_task(
            description=request.description,
            input_data=request.input_data
        )

        return {
            "status": "success",
            "message": "Task assigned automatically.",
            "task": task
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.post("/tasks")
def create_task(request: TaskRequest):

    try:

        task = task_manager.create_task(
            request.description,
            request.assigned_agent,
            request.input_data
        )

        return task

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.get("/tasks")
def get_tasks():

    return list(task_manager.tasks.values())


@app.post("/tasks/{task_id}/reassign")
def reassign_task(task_id: int):

    try:

        result = task_manager.reassign_task(task_id)

        return {
            "message": result
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.post("/tasks/{task_id}/execute")
def execute_task(task_id: int):

    try:

        result = task_manager.execute_task(task_id)

        return {
            "task_id": task_id,
            "execution_status": "completed",
            "result": result
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================
# RESULT VALIDATION AND ADAPTIVE LEARNING
# ==========================================

@app.post("/tasks/{task_id}/validate")
def validate_task(task_id: int):

    try:

        if task_id not in task_manager.tasks:
            raise ValueError("Task does not exist.")

        task = task_manager.tasks[task_id]

        validation_result = validator.validate_result(task)

        task["validation"] = validation_result

        if not validation_result["valid"]:

            return {
                "task_id": task_id,
                "validation": validation_result,
                "learning": {
                    "status": "skipped",
                    "reason": (
                        "Validation failed. "
                        "Network weights were not changed."
                    )
                }
            }

        agent_id = task["assigned_agent"]

        graph = network.graph

        incoming_edges = list(
            graph.in_edges(agent_id, data=True)
        )

        if incoming_edges:

            source, target, data = max(
                incoming_edges,
                key=lambda edge: edge[2]["weight"]
            )

        else:

            outgoing_edges = list(
                graph.out_edges(agent_id, data=True)
            )

            if not outgoing_edges:

                return {
                    "task_id": task_id,
                    "validation": validation_result,
                    "learning": {
                        "status": "skipped",
                        "reason": "No learning connection available."
                    }
                }

            source, target, data = max(
                outgoing_edges,
                key=lambda edge: edge[2]["weight"]
            )

        old_weight, new_weight = learning.train_connection(
            network,
            source,
            target,
            validation_result["reward"]
        )

        return {
            "task_id": task_id,
            "validation": validation_result,
            "learning": {
                "reward": validation_result["reward"],
                "connection": {
                    "source": source,
                    "target": target
                },
                "old_weight": old_weight,
                "new_weight": new_weight,
                "status": "updated"
            }
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================
# AGENT COMMUNICATION
# ==========================================

@app.post("/communication/send")
def send_message(request: MessageRequest):

    try:

        result = communication.send_message(
            request.source,
            request.target,
            request.message
        )

        return {
            "communication_status": "success",
            "message": result
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================
# MESSAGE PROCESSING
# ==========================================

@app.post("/communication/{message_id}/process")
def process_communication_message(message_id: int):

    try:

        result = communication.process_message(message_id)

        return {
            "communication_status": "success",
            "processing": result
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================
# COMMUNICATION HISTORY
# ==========================================

@app.get("/communication/history")
def get_communication_history():

    return {
        "total_messages": len(
            communication.message_history
        ),
        "messages": communication.get_message_history()
    }


# ==========================================
# MULTI-AGENT COLLABORATION
# ==========================================

@app.post("/collaboration/run")
def run_collaboration(request: CollaborationRequest):

    try:

        input_data = request.input_data

        if not input_data:
            raise ValueError("Input data cannot be empty.")

        if not all(
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            for value in input_data
        ):
            raise ValueError("All input values must be numbers.")

        result = collaboration.run_workflow(input_data)

        return result

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================
# RESEARCH EXPERIMENT
# ==========================================

@app.post("/experiments/run")
def run_network_experiment(request: ExperimentRequest):

    try:

        input_data = request.input_data
        reward_scenarios = request.reward_scenarios

        # Validate input data
        if not input_data:
            raise ValueError("Input data cannot be empty.")

        if not all(
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            for value in input_data
        ):
            raise ValueError("All input values must be numbers.")

        # Validate reward sequence
        if not reward_scenarios:
            raise ValueError("Reward sequence cannot be empty.")

        if not all(
            isinstance(reward, (int, float))
            and not isinstance(reward, bool)
            and reward in (0, 1)
            for reward in reward_scenarios
        ):
            raise ValueError("Rewards must contain only 0 or 1.")

        # Create and run a fresh experiment
        experiment = NetworkExperiment()

        result = experiment.run_experiment(
            input_data,
            reward_scenarios=reward_scenarios
        )

        # Save experiment history
        experiment_history.append(result)

        return {
            "status": "success",
            "message": "Network experiment completed.",
            "result": result
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================
# RESEARCH EXPERIMENT HISTORY
# ==========================================

@app.get("/experiments/history")
def get_experiment_history():

    return {
        "total_experiments": len(experiment_history),
        "experiments": experiment_history
    }


# ==========================================
# REPOSITORY INSPECTION
# ==========================================

@app.post("/repository/inspect")
def inspect_repository(request: RepositoryInspectionRequest):

    try:

        result = repository_inspector.inspect_repository(
            request.repository_path
        )

        return {
            "status": "success",
            "message": "Repository inspection completed.",
            "inspection": result
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Repository inspection failed."
        )


# ==========================================
# REPOSITORY-AWARE AUTOMATIC TASK WORKFLOW
# ==========================================

@app.post("/repository/tasks/automatic")
def create_repository_automatic_task(
    request: RepositoryTaskRequest
):

    try:

        # STEP 1: Validate issue description

        if not request.description.strip():
            raise ValueError(
                "Issue description cannot be empty."
            )

        # STEP 2: Inspect the repository

        repository_context = repository_inspector.inspect_repository(
            request.repository_path
        )

        # STEP 3: Prepare repository context for agents

        input_data = {
            "issue_description": request.description,
            "repository_context": repository_context
        }

        # STEP 4: Classify issue and select an agent

        task = task_manager.create_automatic_task(
            description=request.description,
            input_data=input_data
        )

        # STEP 5: Return task and repository information

        return {
            "status": "success",
            "message": "Repository-aware task assigned automatically.",

            "repository": {
                "name": repository_context["repository"],
                "total_files": repository_context["total_files"],
                "total_lines": repository_context["total_lines"],
                "languages": repository_context["languages"]
            },

            "task": task
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )