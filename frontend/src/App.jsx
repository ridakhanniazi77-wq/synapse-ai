import { useState, useEffect } from "react";

import {
  BrainCircuit,
  Network,
  FlaskConical,
  ChartNoAxesCombined,
  Settings,
  Bell,
  RotateCcw,
  Zap,
  Cpu,
  ShieldCheck,
  Activity,
  TrendingUp,
  History,
  Play,
  ChevronRight,
  Power,
  PowerOff,
  Link2,
  CheckCircle2,
  AlertCircle,
  FolderSearch,
  FileCode,
  Search,
  ClipboardCheck,
} from "lucide-react";

import "./App.css";

const API = "http://127.0.0.1:8000";

const DEFAULT_REPOSITORY =
  "C:\\Users\\Rida\\Desktop\\SYNAPSE AI PROJECT";

const agentColors = {
  1: "#9D82FF",
  2: "#46E0B5",
  3: "#FFB86B",
  4: "#59B8FF",
  5: "#FF7EAA",
  6: "#E6D36B",
};

const navigation = [
  { name: "Command Center", icon: BrainCircuit },
  { name: "Repository Analysis", icon: FolderSearch },
  { name: "Agent Laboratory", icon: Network },
  { name: "Learning Laboratory", icon: FlaskConical },
  { name: "Simulation", icon: ChartNoAxesCombined },
  { name: "Research & Analytics", icon: Activity },
  { name: "Experiment Lab", icon: Zap },
];

// --------------------------------------------------
// API REQUEST
// --------------------------------------------------

async function apiRequest(url, options = {}) {
  const response = await fetch(`${API}${url}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
  });

  let data = {};

  try {
    data = await response.json();
  } catch {
    data = {};
  }

  if (!response.ok) {
    throw new Error(
      data.detail ||
      data.message ||
      `Request failed (${response.status})`
    );
  }

  return data;
}

// --------------------------------------------------
// SIDEBAR
// --------------------------------------------------

function Sidebar({ activePage, setActivePage }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <BrainCircuit size={25} />
        </div>

        <div>
          <h2>SYNAPSE AI</h2>
          <span>INTELLIGENCE SYSTEM</span>
        </div>
      </div>

      <div className="sidebar-label">WORKSPACE</div>

      <nav className="sidebar-nav">
        {navigation.map((item) => {
          const Icon = item.icon;

          return (
            <button
              key={item.name}
              className={`nav-item ${
                activePage === item.name ? "active" : ""
              }`}
              onClick={() => setActivePage(item.name)}
            >
              <Icon size={18} />
              <span>{item.name}</span>
              <ChevronRight size={15} className="nav-arrow" />
            </button>
          );
        })}
      </nav>

      <div className="sidebar-bottom">
        <div className="sidebar-label">SYSTEM</div>

        <div className="system-status">
          <span className="status-dot" />
          <span>Adaptive Engine</span>
          <strong>ONLINE</strong>
        </div>

        <div className="user-profile">
          <div className="user-avatar">SA</div>

          <div>
            <strong>System Admin</strong>
            <span>Research Workspace</span>
          </div>

          <Settings size={17} />
        </div>
      </div>
    </aside>
  );
}

// --------------------------------------------------
// HEADER
// --------------------------------------------------

function Header({ activePage, backendOnline }) {
  return (
    <header className="top-header">
      <div className="breadcrumb">
        SYNAPSE AI <span>/</span> WORKSPACE <span>/</span>
        <strong>{activePage}</strong>
      </div>

      <div className="header-actions">
        <div
          className={`backend-indicator ${
            backendOnline ? "online" : "offline"
          }`}
        >
          <span />
          {backendOnline
            ? "BACKEND CONNECTED"
            : "BACKEND DISCONNECTED"}
        </div>

        <button className="icon-button" title="Notifications">
          <Bell size={18} />
        </button>

        <div className="header-avatar">SA</div>
      </div>
    </header>
  );
}

// --------------------------------------------------
// METRIC CARD
// --------------------------------------------------

function MetricCard({
  title,
  value,
  change,
  icon: Icon,
  color = "#9D82FF",
}) {
  return (
    <div className="metric-card">
      <div className="metric-top">
        <span>{title}</span>

        <div
          className="metric-icon"
          style={{
            color,
            background: `${color}18`,
          }}
        >
          <Icon size={19} />
        </div>
      </div>

      <h2>{value}</h2>
      <p>{change}</p>
    </div>
  );
}

// --------------------------------------------------
// NETWORK VISUALIZATION
// --------------------------------------------------

function NetworkVisualization({ network }) {
  const nodes = network?.nodes || [];
  const edges = network?.edges || [];

  const positions = [
    { x: 50, y: 12 },
    { x: 20, y: 36 },
    { x: 80, y: 36 },
    { x: 20, y: 75 },
    { x: 80, y: 75 },
    { x: 50, y: 92 },
  ];

  const findPosition = (id) => {
    const index = nodes.findIndex(
      (node) => Number(node.id) === Number(id)
    );

    return positions[index] || positions[0];
  };

  return (
    <div className="network-panel panel">
      <div className="panel-heading">
        <div>
          <h3>Agent Network Topology</h3>
          <p>Live visualization of agent connections</p>
        </div>

        <span className="activity-count">
          {nodes.length} NODES
        </span>
      </div>

      <div className="network-visual">
        <svg viewBox="0 0 100 100" className="network-svg">
          {edges.map((edge, index) => {
            const source = findPosition(edge.source);
            const target = findPosition(edge.target);

            return (
              <line
                key={index}
                x1={source.x}
                y1={source.y}
                x2={target.x}
                y2={target.y}
                stroke="#6570A8"
                strokeWidth="0.5"
                opacity="0.7"
              />
            );
          })}

          {nodes.map((node, index) => {
            const position = positions[index] || positions[0];
            const color = agentColors[node.id] || "#9D82FF";

            return (
              <g key={node.id}>
                <circle
                  cx={position.x}
                  cy={position.y}
                  r="5"
                  fill={color}
                  opacity="0.22"
                />

                <circle
                  cx={position.x}
                  cy={position.y}
                  r="2.5"
                  fill={color}
                />
              </g>
            );
          })}
        </svg>

        <div className="network-legend">
          {nodes.map((node) => (
            <div key={node.id} className="legend-item">
              <span
                style={{
                  background:
                    agentColors[node.id] || "#9D82FF",
                }}
              />

              {node.name || `Agent ${node.id}`}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

// --------------------------------------------------
// AGENT PANEL
// --------------------------------------------------

function AgentPanel({ agents }) {
  return (
    <div className="panel">
      <div className="panel-heading">
        <div>
          <h3>Agent Network</h3>
          <p>Registered intelligent agents</p>
        </div>

        <span className="activity-count">
          {agents.length} REGISTERED
        </span>
      </div>

      <div className="agent-list">
        {agents.map((agent) => {
          const color = agentColors[agent.id] || "#9D82FF";

          return (
            <div className="agent-row" key={agent.id}>
              <div
                className="agent-symbol"
                style={{
                  color,
                  background: `${color}18`,
                }}
              >
                <Cpu size={18} />
              </div>

              <div className="agent-details">
                <strong>{agent.name}</strong>
                <span>{agent.role}</span>
              </div>

              <div className="agent-status">
                <i
                  style={{
                    background:
                      agent.status === "active"
                        ? "#46E0B5"
                        : "#FF8585",
                  }}
                />

                {agent.status}
              </div>
            </div>
          );
        })}

        {agents.length === 0 && (
          <p>No agents available.</p>
        )}
      </div>
    </div>
  );
}

// --------------------------------------------------
// ACTIVITY PANEL
// --------------------------------------------------

function ActivityPanel({ tasks }) {
  return (
    <div className="panel">
      <div className="panel-heading">
        <div>
          <h3>Recent Tasks</h3>
          <p>Task execution activity</p>
        </div>

        <History size={19} />
      </div>

      {tasks.length === 0 ? (
        <p>No tasks recorded yet.</p>
      ) : (
        <div className="activity-list">
          {tasks.slice().reverse().slice(0, 5).map((task) => (
            <div className="activity-row" key={task.id}>
              <div className="activity-icon">
                <CheckCircle2 size={17} />
              </div>

              <div>
                <strong>
                  Task {task.id}: {task.description}
                </strong>

                <span>
                  Agent {task.assigned_agent} · {task.status}
                </span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

// --------------------------------------------------
// COMMAND CENTER
// --------------------------------------------------

function CommandCenter({
  agents,
  network,
  metrics,
  tasks,
  refreshData,
  loading,
}) {
  return (
    <div className="page-content">
      <div className="welcome-row">
        <div>
          <h1>Command Center</h1>
          <p>
            Monitor your multi-agent intelligence network.
          </p>
        </div>

        <button
          className="secondary-button"
          onClick={refreshData}
        >
          <RotateCcw size={16} />
          Refresh
        </button>
      </div>

      <div className="metrics-grid">
        <MetricCard
          title="Total Agents"
          value={metrics.agents.total_agents}
          change="Registered agents"
          icon={BrainCircuit}
        />

        <MetricCard
          title="Active Agents"
          value={metrics.agents.active_agents}
          change="Currently operational"
          icon={Activity}
          color="#46E0B5"
        />

        <MetricCard
          title="Network Connections"
          value={metrics.network.total_connections}
          change="Active communication links"
          icon={Network}
          color="#59B8FF"
        />

        <MetricCard
          title="Average Weight"
          value={Number(
            metrics.network.average_weight || 0
          ).toFixed(3)}
          change="Network connection strength"
          icon={TrendingUp}
          color="#FFB86B"
        />
      </div>

      <div className="dashboard-grid">
        <NetworkVisualization network={network} />

        <div className="right-dashboard">
          <div className="panel">
            <div className="panel-heading">
              <div>
                <h3>Task Overview</h3>
                <p>Task management statistics</p>
              </div>

              <Zap size={19} />
            </div>

            <div className="task-stat">
              <span>Total Tasks</span>
              <strong>{metrics.tasks.total_tasks}</strong>
            </div>

            <div className="task-stat">
              <span>Reassigned Tasks</span>
              <strong>{metrics.tasks.reassigned_tasks}</strong>
            </div>

            <div className="task-stat">
              <span>Waiting Tasks</span>
              <strong>{metrics.tasks.waiting_tasks}</strong>
            </div>

            <div className="task-stat">
              <span>Assigned Tasks</span>
              <strong>{metrics.tasks.assigned_tasks}</strong>
            </div>
          </div>

          <ActivityPanel tasks={tasks} />
        </div>
      </div>

      <AgentPanel agents={agents} />

      {loading && (
        <p className="loading-text">
          Updating system data...
        </p>
      )}
    </div>
  );
}

// --------------------------------------------------
// REPOSITORY ANALYSIS
// --------------------------------------------------

function RepositoryAnalysis({ refreshData }) {
  const [description, setDescription] = useState("");
  const [repositoryPath, setRepositoryPath] =
    useState(DEFAULT_REPOSITORY);

  const [repository, setRepository] = useState(null);
  const [task, setTask] = useState(null);
  const [execution, setExecution] = useState(null);
  const [validation, setValidation] = useState(null);

  const [creating, setCreating] = useState(false);
  const [executing, setExecuting] = useState(false);
  const [validating, setValidating] = useState(false);

  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const taskId = task?.id ?? task?.task_id;

  const createTask = async (event) => {
    event.preventDefault();

    setError("");
    setMessage("");
    setRepository(null);
    setTask(null);
    setExecution(null);
    setValidation(null);

    if (!description.trim() || !repositoryPath.trim()) {
      setError(
        "Enter both the issue description and repository path."
      );
      return;
    }

    setCreating(true);

    try {
      const data = await apiRequest(
        "/repository/tasks/automatic",
        {
          method: "POST",
          body: JSON.stringify({
            description: description.trim(),
            repository_path: repositoryPath.trim(),
          }),
        }
      );

      setRepository(data.repository || null);
      setTask(data.task || null);

      setMessage(
        data.message ||
        "Repository inspected and task assigned successfully."
      );

      await refreshData();
    } catch (err) {
      setError(err.message);
    } finally {
      setCreating(false);
    }
  };

  const executeTask = async () => {
    if (taskId == null) {
      setError("No task ID is available.");
      return;
    }

    setError("");
    setExecuting(true);

    try {
      const data = await apiRequest(
        `/tasks/${taskId}/execute`,
        { method: "POST" }
      );

      setExecution(data);
      setValidation(null);
      setMessage("Task execution completed.");

      await refreshData();
    } catch (err) {
      setError(err.message);
    } finally {
      setExecuting(false);
    }
  };

  const validateTask = async () => {
    if (taskId == null) {
      setError("No task ID is available.");
      return;
    }

    setError("");
    setValidating(true);

    try {
      const data = await apiRequest(
        `/tasks/${taskId}/validate`,
        { method: "POST" }
      );

      setValidation(data);

      setMessage(
        data.validation?.valid
          ? "Validation successful. Adaptive learning was updated."
          : "Validation completed."
      );

      await refreshData();
    } catch (err) {
      setError(err.message);
    } finally {
      setValidating(false);
    }
  };

  const classification = task?.classification || {};
  const selectionScores = task?.selection_scores || {};

  return (
    <div className="page-content">
      <div className="welcome-row">
        <div>
          <h1>Repository Analysis</h1>
          <p>
            Inspect a software repository and automatically
            assign an intelligent agent to investigate an issue.
          </p>
        </div>

        <button
          className="secondary-button"
          onClick={refreshData}
        >
          <RotateCcw size={16} />
          Refresh System
        </button>
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>New Repository Task</h3>
            <p>
              Provide a software issue and the local repository path.
            </p>
          </div>

          <FolderSearch size={22} />
        </div>

        <form onSubmit={createTask}>
          <div className="form-group">
            <label>Repository Folder Path</label>

            <input
              type="text"
              value={repositoryPath}
              onChange={(event) =>
                setRepositoryPath(event.target.value)
              }
              required
            />
          </div>

          <div className="form-group">
            <label>Software Issue Description</label>

            <textarea
              rows="5"
              value={description}
              onChange={(event) =>
                setDescription(event.target.value)
              }
              placeholder="Describe the software issue..."
              required
            />
          </div>

          <button
            type="submit"
            className="primary-button"
            disabled={creating}
          >
            <Search size={16} />

            {creating
              ? "Inspecting Repository..."
              : "Inspect Repository & Assign Agent"}
          </button>
        </form>
      </div>

      {error && (
        <div className="panel">
          <p className="error-message">
            <AlertCircle size={17} />
            {error}
          </p>
        </div>
      )}

      {message && (
        <div className="panel">
          <p className="success-message">
            <CheckCircle2 size={17} />
            {message}
          </p>
        </div>
      )}

      {repository && (
        <div className="panel">
          <div className="panel-heading">
            <div>
              <h3>Repository Inspection Results</h3>
              <p>Repository information returned by the backend</p>
            </div>

            <FileCode size={21} />
          </div>

          <div className="metrics-grid">
            <MetricCard
              title="Repository Files"
              value={repository.total_files ?? 0}
              change="Supported source files"
              icon={FileCode}
            />

            <MetricCard
              title="Total Lines"
              value={repository.total_lines ?? 0}
              change="Lines inspected"
              icon={ChartNoAxesCombined}
              color="#46E0B5"
            />

            <MetricCard
              title="Languages"
              value={Object.keys(repository.languages || {}).length}
              change="Detected file types"
              icon={BrainCircuit}
              color="#59B8FF"
            />
          </div>

          <div className="task-stat">
            <span>Repository</span>
            <strong>{repository.name}</strong>
          </div>

          <div className="task-stat">
            <span>Languages</span>
            <strong>
              {Object.entries(repository.languages || {})
                .map(([language, count]) => `${language}: ${count}`)
                .join(" · ") || "Not available"}
            </strong>
          </div>
        </div>
      )}

      {task && (
        <div className="panel">
          <div className="panel-heading">
            <div>
              <h3>Automatic Agent Assignment</h3>
              <p>Classification and task assignment results</p>
            </div>

            <BrainCircuit size={22} />
          </div>

          <div className="task-stat">
            <span>Task ID</span>
            <strong>{taskId ?? "Not available"}</strong>
          </div>

          <div className="task-stat">
            <span>Assigned Agent</span>
            <strong>
              Agent {task.assigned_agent ?? task.agent_id ?? "N/A"}
            </strong>
          </div>

          <div className="task-stat">
            <span>Task Status</span>
            <strong>{task.status || "Assigned"}</strong>
          </div>

          <div className="task-stat">
            <span>Assignment Method</span>
            <strong>{task.assignment_method || "Automatic"}</strong>
          </div>

          <div className="task-stat">
            <span>Predicted Category</span>
            <strong>
              {classification.category ||
                classification.predicted_category ||
                "Not available"}
            </strong>
          </div>

          {classification.confidence != null && (
            <div className="task-stat">
              <span>Classification Confidence</span>
              <strong>
                {(classification.confidence * 100).toFixed(2)}%
              </strong>
            </div>
          )}

          {Object.keys(selectionScores).length > 0 && (
            <>
              <div className="panel-heading">
                <h3>Agent Selection Scores</h3>
              </div>

              {Object.entries(selectionScores).map(
                ([agent, score]) => (
                  <div className="task-stat" key={agent}>
                    <span>Agent {agent}</span>
                    <strong>
                      {typeof score === "number"
                        ? score.toFixed(3)
                        : String(score)}
                    </strong>
                  </div>
                )
              )}
            </>
          )}

          <button
            className="primary-button"
            onClick={executeTask}
            disabled={executing || execution != null}
          >
            <Play size={16} />

            {executing
              ? "Executing..."
              : execution
                ? "Task Executed"
                : "Execute Assigned Task"}
          </button>

          {execution && (
            <div className="connections-section">
              <div className="panel-heading">
                <h3>Execution Result</h3>
                <CheckCircle2 size={20} />
              </div>

              <pre className="experiment-result">
                {JSON.stringify(
                  execution.result ?? execution,
                  null,
                  2
                )}
              </pre>

              <button
                className="primary-button"
                onClick={validateTask}
                disabled={validating || validation != null}
              >
                <ClipboardCheck size={16} />

                {validating
                  ? "Validating..."
                  : validation
                    ? "Validation Completed"
                    : "Validate Result & Update Learning"}
              </button>
            </div>
          )}

          {validation && (
            <div className="connections-section">
              <div className="panel-heading">
                <h3>Validation Results</h3>
                <ShieldCheck size={21} />
              </div>

              <div className="task-stat">
                <span>Validation Status</span>
                <strong>
                  {validation.validation?.valid
                    ? "Valid"
                    : "Not Valid"}
                </strong>
              </div>

              <div className="task-stat">
                <span>Reward</span>
                <strong>
                  {validation.validation?.reward ?? "N/A"}
                </strong>
              </div>

              <div className="task-stat">
                <span>Validation Message</span>
                <strong>
                  {validation.validation?.message ||
                    "No message returned"}
                </strong>
              </div>

              <div className="task-stat">
                <span>Learning Status</span>
                <strong>
                  {validation.learning?.status || "Not available"}
                </strong>
              </div>

              <pre className="experiment-result">
                {JSON.stringify(
                  validation.learning || {},
                  null,
                  2
                )}
              </pre>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

// --------------------------------------------------
// AGENT LABORATORY
// --------------------------------------------------

function AgentLaboratory({ agents, refreshData }) {
  const [selectedAgent, setSelectedAgent] = useState("1");
  const [connections, setConnections] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const loadConnections = async () => {
    setError("");
    setLoading(true);

    try {
      const data = await apiRequest(
        `/recovery/connections/${selectedAgent}`
      );

      setConnections(
        Array.isArray(data)
          ? data
          : data.connections || data.neighbors || []
      );
    } catch (err) {
      setError(err.message);
      setConnections([]);
    } finally {
      setLoading(false);
    }
  };

  const changeAgentStatus = async (action) => {
    setError("");
    setMessage("");

    try {
      await apiRequest(
        `/agents/${selectedAgent}/${action}`,
        { method: "POST" }
      );

      setMessage(
        `Agent ${selectedAgent} ${action}d successfully.`
      );

      await refreshData();
      await loadConnections();
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    loadConnections();
  }, [selectedAgent]);

  const agent = agents.find(
    (item) => Number(item.id) === Number(selectedAgent)
  );

  return (
    <div className="page-content">
      <div className="welcome-row">
        <div>
          <h1>Agent Laboratory</h1>
          <p>
            Manage agents and inspect their network connections.
          </p>
        </div>

        <button
          className="secondary-button"
          onClick={refreshData}
        >
          <RotateCcw size={16} />
          Refresh Agents
        </button>
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Agent Management</h3>
            <p>Select an agent to inspect or change its status.</p>
          </div>

          <Cpu size={22} />
        </div>

        <div className="form-group">
          <label>Select Agent</label>

          <select
            value={selectedAgent}
            onChange={(event) =>
              setSelectedAgent(event.target.value)
            }
          >
            {agents.map((item) => (
              <option key={item.id} value={item.id}>
                Agent {item.id} — {item.name}
              </option>
            ))}
          </select>
        </div>

        {agent && (
          <>
            <div className="task-stat">
              <span>Agent Name</span>
              <strong>{agent.name}</strong>
            </div>

            <div className="task-stat">
              <span>Responsibility</span>
              <strong>{agent.role}</strong>
            </div>

            <div className="task-stat">
              <span>Current Status</span>
              <strong>{agent.status}</strong>
            </div>

            <div className="agent-controls">
              <button
                className="primary-button"
                onClick={() => changeAgentStatus("deactivate")}
                disabled={agent.status !== "active"}
              >
                <PowerOff size={16} />
                Deactivate Agent
              </button>

              <button
                className="secondary-button"
                onClick={() => changeAgentStatus("reactivate")}
                disabled={agent.status === "active"}
              >
                <Power size={16} />
                Reactivate Agent
              </button>
            </div>
          </>
        )}

        {message && (
          <p className="success-message">
            <CheckCircle2 size={17} /> {message}
          </p>
        )}

        {error && (
          <p className="error-message">
            <AlertCircle size={17} /> {error}
          </p>
        )}
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Agent Connections</h3>
            <p>
              Connections retrieved from the recovery endpoint.
            </p>
          </div>

          <Link2 size={20} />
        </div>

        {loading ? (
          <p>Loading connections...</p>
        ) : connections.length === 0 ? (
          <p>No connection information available.</p>
        ) : (
          connections.map((connection, index) => (
            <div className="task-stat" key={index}>
              <span>
                {typeof connection === "object"
                  ? `Agent ${
                      connection.id ??
                      connection.agent_id ??
                      connection.target ??
                      index + 1
                    }`
                  : `Connected Agent ${connection}`}
              </span>

              <strong>
                {typeof connection === "object"
                  ? connection.weight ??
                    connection.status ??
                    "Connected"
                  : "Connected"}
              </strong>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

// --------------------------------------------------
// LEARNING LABORATORY
// --------------------------------------------------

function LearningLaboratory({
  agents,
  network,
  refreshData,
}) {
  const [source, setSource] = useState("1");
  const [target, setTarget] = useState("2");
  const [reward, setReward] = useState("1");

  const [learningResult, setLearningResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const edges = network?.edges || [];
  const nodes = network?.nodes || [];

  const selectedEdge = edges.find(
    (edge) =>
      Number(edge.source) === Number(source) &&
      Number(edge.target) === Number(target)
  );

  const getAgentName = (id) => {
    const agent = agents.find(
      (item) => Number(item.id) === Number(id)
    );

    return agent?.name || `Agent ${id}`;
  };

  const updateLearning = async () => {
    setError("");
    setMessage("");
    setLearningResult(null);

    const rewardValue = Number(reward);

    if (!source || !target) {
      setError("Select both source and target agents.");
      return;
    }

    if (Number(source) === Number(target)) {
      setError(
        "Source and target agents must be different."
      );
      return;
    }

    if (
      !Number.isFinite(rewardValue) ||
      rewardValue < 0 ||
      rewardValue > 1
    ) {
      setError("Reward must be between 0 and 1.");
      return;
    }

    if (!selectedEdge) {
      setError(
        "This directed connection does not exist."
      );
      return;
    }

    const previousWeight = Number(selectedEdge.weight);

    setLoading(true);

    try {
      const result = await apiRequest(
        `/learn/${source}/${target}?reward=${rewardValue}`,
        { method: "POST" }
      );

      const updatedNetwork = await apiRequest("/network");

      const updatedEdge = (updatedNetwork.edges || []).find(
        (edge) =>
          Number(edge.source) === Number(source) &&
          Number(edge.target) === Number(target)
      );

      const newWeight =
        result.new_weight ??
        updatedEdge?.weight ??
        previousWeight;

      const comparison = {
        source: Number(source),
        target: Number(target),
        old_weight: result.old_weight ?? previousWeight,
        new_weight: newWeight,
        reward: result.reward ?? rewardValue,
        change:
          Number(newWeight) -
          Number(result.old_weight ?? previousWeight),
      };

      setLearningResult(comparison);

      setHistory((previous) => [
        {
          ...comparison,
          time: new Date().toLocaleTimeString(),
        },
        ...previous,
      ]);

      setMessage(
        "Connection learning updated successfully."
      );

      await refreshData();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-content">
      <div className="welcome-row">
        <div>
          <h1>Learning Laboratory</h1>
          <p>
            Test reward-based adaptive learning between connected agents.
          </p>
        </div>

        <button
          className="secondary-button"
          onClick={refreshData}
        >
          <RotateCcw size={16} />
          Refresh Network
        </button>
      </div>

      <div className="metrics-grid">
        <MetricCard
          title="Network Agents"
          value={nodes.length}
          change="Registered nodes"
          icon={BrainCircuit}
        />

        <MetricCard
          title="Network Connections"
          value={edges.length}
          change="Directed connections"
          icon={Network}
          color="#59B8FF"
        />

        <MetricCard
          title="Learning Updates"
          value={history.length}
          change="Updates this session"
          icon={TrendingUp}
          color="#46E0B5"
        />
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Adaptive Connection Learning</h3>
            <p>
              Choose a directed connection and provide a reward.
            </p>
          </div>

          <FlaskConical size={22} />
        </div>

        <div className="form-group">
          <label>Source Agent</label>

          <select
            value={source}
            onChange={(event) => {
              setSource(event.target.value);
              setLearningResult(null);
            }}
          >
            {agents.map((agent) => (
              <option key={agent.id} value={agent.id}>
                Agent {agent.id} — {agent.name}
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label>Target Agent</label>

          <select
            value={target}
            onChange={(event) => {
              setTarget(event.target.value);
              setLearningResult(null);
            }}
          >
            {agents.map((agent) => (
              <option key={agent.id} value={agent.id}>
                Agent {agent.id} — {agent.name}
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label>Reward (0 to 1)</label>

          <input
            type="number"
            min="0"
            max="1"
            step="0.1"
            value={reward}
            onChange={(event) =>
              setReward(event.target.value)
            }
          />
        </div>

        <div className="task-stat">
          <span>Selected Connection</span>
          <strong>
            {getAgentName(source)} → {getAgentName(target)}
          </strong>
        </div>

        <div className="task-stat">
          <span>Current Connection Weight</span>
          <strong>
            {selectedEdge
              ? Number(selectedEdge.weight).toFixed(3)
              : "Connection unavailable"}
          </strong>
        </div>

        <button
          className="primary-button"
          onClick={updateLearning}
          disabled={loading || !selectedEdge}
        >
          <TrendingUp size={16} />

          {loading
            ? "Updating Learning..."
            : "Update Learning"}
        </button>

        {error && (
          <p className="error-message">
            <AlertCircle size={17} /> {error}
          </p>
        )}

        {message && (
          <p className="success-message">
            <CheckCircle2 size={17} /> {message}
          </p>
        )}
      </div>

      {learningResult && (
        <div className="panel">
          <div className="panel-heading">
            <div>
              <h3>Learning Update Results</h3>
              <p>Actual values returned by your backend.</p>
            </div>

            <TrendingUp size={22} />
          </div>

          <div className="task-stat">
            <span>Source Agent</span>
            <strong>{learningResult.source}</strong>
          </div>

          <div className="task-stat">
            <span>Target Agent</span>
            <strong>{learningResult.target}</strong>
          </div>

          <div className="task-stat">
            <span>Previous Weight</span>
            <strong>
              {Number(learningResult.old_weight).toFixed(3)}
            </strong>
          </div>

          <div className="task-stat">
            <span>Updated Weight</span>
            <strong>
              {Number(learningResult.new_weight).toFixed(3)}
            </strong>
          </div>

          <div className="task-stat">
            <span>Weight Change</span>
            <strong>
              {learningResult.change >= 0 ? "+" : ""}
              {learningResult.change.toFixed(3)}
            </strong>
          </div>

          <div className="task-stat">
            <span>Reward</span>
            <strong>{learningResult.reward}</strong>
          </div>
        </div>
      )}

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Network Connection Weights</h3>
            <p>
              Current weights retrieved from the backend.
            </p>
          </div>

          <Network size={20} />
        </div>

        {edges.map((edge, index) => (
          <div className="task-stat" key={index}>
            <span>
              Agent {edge.source} → Agent {edge.target}
            </span>

            <strong>
              {Number(edge.weight).toFixed(3)}
            </strong>
          </div>
        ))}
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Learning History</h3>
            <p>
              Updates recorded during this frontend session.
            </p>
          </div>

          <History size={20} />
        </div>

        {history.length === 0 ? (
          <p>No learning updates recorded yet.</p>
        ) : (
          history.map((item, index) => (
            <div className="task-stat" key={index}>
              <span>
                Agent {item.source} → Agent {item.target}
                {" · "}
                {item.time}
              </span>

              <strong>
                {item.old_weight.toFixed(3)}
                {" → "}
                {item.new_weight.toFixed(3)}
              </strong>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

// --------------------------------------------------
// EXPERIMENT LAB
// --------------------------------------------------

function ExperimentLab({
  history,
  loading,
  error,
  runExperiment,
  loadHistory,
}) {
  const [rewardInput, setRewardInput] = useState("1,0,1,0,1");
  const [inputError, setInputError] = useState("");

  const handleRunExperiment = () => {
    const values = rewardInput
      .split(",")
      .map((value) => value.trim());

    if (
      values.length === 0 ||
      values.some(
        (value) => value !== "0" && value !== "1"
      )
    ) {
      setInputError(
        "Enter only 0 or 1, separated by commas."
      );
      return;
    }

    if (values.length !== 5) {
      setInputError(
        "Enter exactly 5 reward values."
      );
      return;
    }

    setInputError("");

    runExperiment(values.map(Number));
  };

  return (
    <div className="page-content">
      <div className="welcome-row">
        <div>
          <h1>Experiment Laboratory</h1>
          <p>
            Compare fixed and adaptive network behavior.
          </p>
        </div>

        <button
          className="secondary-button"
          onClick={loadHistory}
        >
          <History size={16} />
          Refresh History
        </button>
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Network Learning Experiment</h3>
            <p>
              Configure rewards and compare network performance.
            </p>
          </div>

          <FlaskConical size={22} />
        </div>

        <div className="form-group">
          <label>Reward Sequence</label>

          <input
            type="text"
            value={rewardInput}
            onChange={(event) => {
              setRewardInput(event.target.value);
              setInputError("");
            }}
            placeholder="Example: 1,0,1,1,0"
          />

          <small>
            Enter exactly five values. Use 1 for a positive
            reward and 0 for a negative reward.
          </small>
        </div>

        <div className="task-stat">
          <span>Configured Rewards</span>
          <strong>
            {rewardInput || "Not configured"}
          </strong>
        </div>

        {inputError && (
          <p className="error-message">
            {inputError}
          </p>
        )}

        <button
          className="primary-button"
          onClick={handleRunExperiment}
          disabled={loading}
        >
          <Play size={16} />

          {loading
            ? "Running Experiment..."
            : "Run Experiment"}
        </button>

        {error && (
          <p className="error-message">{error}</p>
        )}
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Experiment History</h3>
            <p>Previously executed experiments</p>
          </div>

          <History size={19} />
        </div>

        {history.length === 0 ? (
          <p>No experiment history available yet.</p>
        ) : (
          <div className="activity-list">
            {history.slice().reverse().map((item, index) => (
              <div className="activity-row" key={index}>
                <div className="activity-icon">
                  <FlaskConical size={17} />
                </div>

                <div>
                  <strong>
                    Experiment {item.experiment_id || index + 1}
                  </strong>

                  <span>
                    {item.status || "Completed"}
                  </span>

                  <pre className="experiment-result">
                    {JSON.stringify(item, null, 2)}
                  </pre>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}


// --------------------------------------------------
// SIMULATION
// --------------------------------------------------

function Simulation({ network, metrics, tasks, refreshData, loadHistory }) {
  const [rewardInput, setRewardInput] = useState("1,1,1,1,1");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const runSimulation = async () => {
    setError("");
    setResult(null);

    const values = rewardInput.split(",").map((value) => value.trim());
    if (values.length !== 5 || values.some((value) => value !== "0" && value !== "1")) {
      setError("Enter exactly five rewards, each either 0 or 1, separated by commas.");
      return;
    }

    setLoading(true);
    try {
      const data = await apiRequest("/experiments/run", {
        method: "POST",
        body: JSON.stringify({
          input_data: [45, 60, 75, 80, 90],
          reward_scenarios: values.map(Number),
        }),
      });
      setResult(data);
      await Promise.all([refreshData(), loadHistory()]);
    } catch (err) {
      setError(err.message || "The simulation could not be completed.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-content">
      <div className="welcome-row">
        <div>
          <h1>Network Simulation</h1>
          <p>Run a real fixed-versus-adaptive network experiment using the backend simulation.</p>
        </div>
        <button className="secondary-button" onClick={() => Promise.all([refreshData(), loadHistory()])}>
          <RotateCcw size={16} /> Refresh Data
        </button>
      </div>

      <div className="metrics-grid">
        <MetricCard title="Network Agents" value={network.nodes.length} change="Current network nodes" icon={BrainCircuit} />
        <MetricCard title="Connections" value={network.edges.length} change="Current directed links" icon={Network} color="#59B8FF" />
        <MetricCard title="Average Weight" value={Number(metrics.network.average_weight || 0).toFixed(3)} change="Current network strength" icon={TrendingUp} color="#46E0B5" />
        <MetricCard title="Recorded Tasks" value={tasks.length} change="Tasks currently available" icon={Activity} color="#FFB86B" />
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Fixed vs Adaptive Simulation</h3>
            <p>Choose five reward outcomes and run the backend experiment.</p>
          </div>
          <FlaskConical size={22} />
        </div>

        <div className="form-group">
          <label>Reward Sequence</label>
          <input
            type="text"
            value={rewardInput}
            onChange={(event) => setRewardInput(event.target.value)}
            placeholder="1,1,1,1,1"
          />
          <small>Use exactly five values: 1 represents a positive reward and 0 represents no reward.</small>
        </div>

        <button className="primary-button" onClick={runSimulation} disabled={loading}>
          <Play size={16} /> {loading ? "Running Simulation..." : "Run Network Simulation"}
        </button>

        {error && <p className="error-message"><AlertCircle size={17} /> {error}</p>}
      </div>

      {result && (
        <div className="panel">
          <div className="panel-heading">
            <div>
              <h3>Simulation Results</h3>
              <p>Actual response returned by the Synapse AI backend.</p>
            </div>
            <CheckCircle2 size={21} />
          </div>
          <pre className="experiment-result">{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Current Network Structure</h3>
            <p>Live nodes and connection weights from the backend.</p>
          </div>
          <Network size={20} />
        </div>
        {network.edges.length === 0 ? (
          <p>No network connections were returned.</p>
        ) : (
          network.edges.map((edge, index) => (
            <div className="task-stat" key={`${edge.source}-${edge.target}-${index}`}>
              <span>Agent {edge.source} → Agent {edge.target}</span>
              <strong>{Number(edge.weight || 0).toFixed(3)}</strong>
            </div>
          ))
        )}
      </div>
    </div>
  );
}


// --------------------------------------------------
// RESEARCH & ANALYTICS
// --------------------------------------------------

function ResearchAnalytics({ agents, network, metrics, tasks, history, refreshData, loadHistory }) {
  const completedTasks = tasks.filter((task) =>
    ["completed", "complete", "validated", "success"].includes(String(task.status || "").toLowerCase())
  ).length;
  const reassignedTasks = tasks.filter((task) =>
    String(task.status || "").toLowerCase().includes("reassign")
  ).length;
  const activeAgents = agents.filter((agent) => agent.status === "active").length;

  return (
    <div className="page-content">
      <div className="welcome-row">
        <div>
          <h1>Research & Analytics</h1>
          <p>Review live agent, network, task, and experiment data collected by Synapse AI.</p>
        </div>
        <button className="secondary-button" onClick={() => Promise.all([refreshData(), loadHistory()])}>
          <RotateCcw size={16} /> Refresh Analytics
        </button>
      </div>

      <div className="metrics-grid">
        <MetricCard title="Total Agents" value={agents.length} change={`${activeAgents} currently active`} icon={BrainCircuit} />
        <MetricCard title="Network Links" value={network.edges.length} change="Directed connections" icon={Network} color="#59B8FF" />
        <MetricCard title="Completed Tasks" value={completedTasks} change={`Out of ${tasks.length} recorded tasks`} icon={CheckCircle2} color="#46E0B5" />
        <MetricCard title="Experiments" value={history.length} change="Saved experiment records" icon={FlaskConical} color="#FFB86B" />
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Agent Performance Overview</h3>
            <p>Current agent status and assigned responsibilities.</p>
          </div>
          <Cpu size={21} />
        </div>
        {agents.length === 0 ? (
          <p>No agent records are available.</p>
        ) : (
          agents.map((agent) => (
            <div className="task-stat" key={agent.id}>
              <span>Agent {agent.id} — {agent.name} ({agent.role})</span>
              <strong>{agent.status || "Unknown"}</strong>
            </div>
          ))
        )}
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Network Analytics</h3>
            <p>Values calculated or reported by the backend.</p>
          </div>
          <ChartNoAxesCombined size={21} />
        </div>
        <div className="task-stat">
          <span>Total Connections</span>
          <strong>{metrics.network.total_connections ?? network.edges.length}</strong>
        </div>
        <div className="task-stat">
          <span>Average Connection Weight</span>
          <strong>{Number(metrics.network.average_weight || 0).toFixed(4)}</strong>
        </div>
        <div className="task-stat">
          <span>Active Agents</span>
          <strong>{metrics.agents.active_agents ?? activeAgents}</strong>
        </div>
        <div className="task-stat">
          <span>Inactive Agents</span>
          <strong>{metrics.agents.inactive_agents ?? Math.max(0, agents.length - activeAgents)}</strong>
        </div>
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Task Analytics</h3>
            <p>Summary of tasks currently returned by the backend.</p>
          </div>
          <ClipboardCheck size={21} />
        </div>
        <div className="task-stat"><span>Total Tasks</span><strong>{metrics.tasks.total_tasks ?? tasks.length}</strong></div>
        <div className="task-stat"><span>Completed Tasks (status-based)</span><strong>{completedTasks}</strong></div>
        <div className="task-stat"><span>Reassigned Tasks (status-based)</span><strong>{reassignedTasks}</strong></div>
        <div className="task-stat"><span>Waiting Tasks</span><strong>{metrics.tasks.waiting_tasks ?? 0}</strong></div>
        {tasks.slice().reverse().slice(0, 8).map((task) => (
          <div className="task-stat" key={task.id}>
            <span>Task {task.id}: {task.description || "No description"}</span>
            <strong>{task.status || "Unknown"} · Agent {task.assigned_agent ?? "N/A"}</strong>
          </div>
        ))}
      </div>

      <div className="panel">
        <div className="panel-heading">
          <div>
            <h3>Experiment Research History</h3>
            <p>Previously saved simulation and experiment records.</p>
          </div>
          <History size={20} />
        </div>
        {history.length === 0 ? (
          <p>No saved experiments are available yet. Run a simulation to create a record.</p>
        ) : (
          history.slice().reverse().map((item, index) => (
            <div className="activity-row" key={item.experiment_id || index}>
              <div className="activity-icon"><FlaskConical size={17} /></div>
              <div>
                <strong>Experiment {item.experiment_id || index + 1}</strong>
                <span>{item.status || "Recorded"}</span>
                <pre className="experiment-result">{JSON.stringify(item, null, 2)}</pre>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}


// --------------------------------------------------
// COMING SOON
// --------------------------------------------------

function ComingSoon({ page, setActivePage }) {
  return (
    <div className="page-content">
      <div className="panel coming-soon">
        <BrainCircuit size={42} />

        <h2>{page}</h2>

        <p>
          This research module is planned for the next
          development stage.
        </p>

        <button
          className="primary-button"
          onClick={() => setActivePage("Command Center")}
        >
          Return to Command Center
        </button>
      </div>
    </div>
  );
}

// --------------------------------------------------
// MAIN APP
// --------------------------------------------------

export default function App() {
  const [activePage, setActivePage] = useState("Command Center");

  const [agents, setAgents] = useState([]);

  const [network, setNetwork] = useState({
    nodes: [],
    edges: [],
  });

  const [tasks, setTasks] = useState([]);

  const [metrics, setMetrics] = useState({
    agents: {
      total_agents: 0,
      active_agents: 0,
      inactive_agents: 0,
    },

    network: {
      total_connections: 0,
      average_weight: 0,
    },

    tasks: {
      total_tasks: 0,
      reassigned_tasks: 0,
      waiting_tasks: 0,
      assigned_tasks: 0,
    },
  });

  const [backendOnline, setBackendOnline] = useState(false);
  const [loading, setLoading] = useState(false);

  const [experimentHistory, setExperimentHistory] = useState([]);
  const [experimentLoading, setExperimentLoading] = useState(false);
  const [experimentError, setExperimentError] = useState("");

  // ----------------------------------------------
  // FETCH DASHBOARD DATA
  // ----------------------------------------------

  const refreshData = async () => {
    setLoading(true);

    try {
      const [
        agentsData,
        networkData,
        metricsData,
        tasksData,
      ] = await Promise.all([
        apiRequest("/agents"),
        apiRequest("/network"),
        apiRequest("/metrics"),
        apiRequest("/tasks"),
      ]);

      // Normalize API responses so the UI always receives arrays.
      const agentList = Array.isArray(agentsData)
        ? agentsData
        : Array.isArray(agentsData?.agents)
          ? agentsData.agents
          : [];

      const taskList = Array.isArray(tasksData)
        ? tasksData
        : Array.isArray(tasksData?.tasks)
          ? tasksData.tasks
          : [];

      const networkResult = networkData?.network || networkData || {};
      const networkNodes = Array.isArray(networkResult.nodes)
        ? networkResult.nodes
        : [];
      const networkEdges = Array.isArray(networkResult.edges)
        ? networkResult.edges
        : [];

      setAgents(agentList);
      setNetwork({ nodes: networkNodes, edges: networkEdges });
      setTasks(taskList);

      const metricSource = metricsData || {};

      setMetrics({
        agents: {
          total_agents:
            metricSource.agents?.total_agents ??
            metricSource.total_agents ??
            agentList.length,

          active_agents:
            metricSource.agents?.active_agents ??
            metricSource.active_agents ??
            agentList.filter(
              (agent) => agent.status === "active"
            ).length,

          inactive_agents:
            metricSource.agents?.inactive_agents ??
            metricSource.inactive_agents ??
            agentList.filter(
              (agent) => agent.status !== "active"
            ).length,
        },

        network: {
          total_connections:
            metricSource.network?.total_connections ??
            metricSource.total_connections ??
            networkData.edges?.length ??
            0,

          average_weight:
            metricSource.network?.average_weight ??
            metricSource.average_weight ??
            0,
        },

        tasks: {
          total_tasks:
            metricSource.tasks?.total_tasks ??
            metricSource.total_tasks ??
            taskList.length,

          reassigned_tasks:
            metricSource.tasks?.reassigned_tasks ??
            metricSource.reassigned_tasks ??
            0,

          waiting_tasks:
            metricSource.tasks?.waiting_tasks ??
            metricSource.waiting_tasks ??
            0,

          assigned_tasks:
            metricSource.tasks?.assigned_tasks ??
            metricSource.assigned_tasks ??
            0,
        },
      });

      setBackendOnline(true);
    } catch (err) {
      console.error("Dashboard error:", err);
      setBackendOnline(false);
    } finally {
      setLoading(false);
    }
  };

  // ----------------------------------------------
  // EXPERIMENT HISTORY
  // ----------------------------------------------

  const loadExperimentHistory = async () => {
    try {
      const data = await apiRequest("/experiments/history");

      setExperimentHistory(
        Array.isArray(data)
          ? data
          : data.history || data.experiments || []
      );
    } catch (err) {
      console.error(
        "Experiment history error:",
        err
      );
    }
  };

  // ----------------------------------------------
  // RUN EXPERIMENT
  // ----------------------------------------------

  const runExperiment = async (rewardScenarios) => {
    setExperimentLoading(true);
    setExperimentError("");

    try {
      const data = await apiRequest(
        "/experiments/run",
        {
          method: "POST",

          body: JSON.stringify({
            input_data: [45, 60, 75, 80, 90],
            reward_scenarios: rewardScenarios,
          }),
        }
      );

      await loadExperimentHistory();

      console.log("Experiment result:", data);

      alert("Experiment completed successfully!");
    } catch (err) {
      setExperimentError(err.message);
    } finally {
      setExperimentLoading(false);
    }
  };

  // ----------------------------------------------
  // INITIAL DATA LOAD
  // ----------------------------------------------

  useEffect(() => {
    refreshData();
    loadExperimentHistory();
  }, []);

  // ----------------------------------------------
  // PAGE CONTENT
  // ----------------------------------------------

  const renderPage = () => {
    switch (activePage) {
      case "Command Center":
        return (
          <CommandCenter
            agents={agents}
            network={network}
            tasks={tasks}
            metrics={metrics}
            loading={loading}
            refreshData={refreshData}
          />
        );

      case "Repository Analysis":
        return (
          <RepositoryAnalysis
            refreshData={refreshData}
          />
        );

      case "Agent Laboratory":
        return (
          <AgentLaboratory
            agents={agents}
            refreshData={refreshData}
          />
        );

      case "Learning Laboratory":
        return (
          <LearningLaboratory
            agents={agents}
            network={network}
            refreshData={refreshData}
          />
        );

      case "Experiment Lab":
        return (
          <ExperimentLab
            history={experimentHistory}
            loading={experimentLoading}
            error={experimentError}
            runExperiment={runExperiment}
            loadHistory={loadExperimentHistory}
          />
        );

      case "Simulation":
        return (
          <Simulation
            network={network}
            metrics={metrics}
            tasks={tasks}
            refreshData={refreshData}
            loadHistory={loadExperimentHistory}
          />
        );

      case "Research & Analytics":
        return (
          <ResearchAnalytics
            agents={agents}
            network={network}
            metrics={metrics}
            tasks={tasks}
            history={experimentHistory}
            refreshData={refreshData}
            loadHistory={loadExperimentHistory}
          />
        );

      default:
        return (
          <ComingSoon
            page={activePage}
            setActivePage={setActivePage}
          />
        );
    }
  };

  // ----------------------------------------------
  // APP LAYOUT
  // ----------------------------------------------

  return (
    <div className="app-shell">
      <Sidebar
        activePage={activePage}
        setActivePage={setActivePage}
      />

      <main className="main-content">
        <Header
          activePage={activePage}
          backendOnline={backendOnline}
        />

        {renderPage()}
      </main>
    </div>
  );
}