\# SYNAPSE AI

\### An Adaptive Multi-Agent System for Intelligent Software Engineering Task Allocation



\*\*Synapse AI\*\* is an adaptive multi-agent artificial intelligence system designed to analyze software-engineering tasks, classify them using machine learning, and coordinate specialized agents to handle different responsibilities.



The system uses a connected agent network and feedback-based adaptive learning to improve task allocation decisions.



\---



\## 1. Project Overview



Software-engineering tasks can involve multiple types of work, including analysis, reasoning, computation, validation, and performance monitoring.



Assigning every task to the same processing route may not always be effective.



Synapse AI addresses this problem through a multi-agent architecture in which different agents have specialized responsibilities. A machine-learning classifier helps identify task categories, while an adaptive network adjusts connection weights using feedback.



\## 2. Main Objectives



\- Develop a multi-agent architecture for software-engineering tasks.

\- Implement machine-learning-based task classification.

\- Support automatic agent selection and task allocation.

\- Implement adaptive learning using reward-based feedback.

\- Support agent deactivation, recovery, and reassignment.

\- Evaluate fixed and adaptive network behaviour through experiments.

\- Monitor system activity through an interactive dashboard.



\## 3. System Architecture



Synapse AI contains six specialized agents:



| Agent | Name | Responsibility |

|---|---|---|

| 1 | Coordinator | Task orchestration |

| 2 | Analysis | Pattern and data analysis |

| 3 | Reasoning | Logical reasoning |

| 4 | Computation | Numerical processing |

| 5 | Validation | Result verification |

| 6 | Performance | Network optimization |



The agents communicate through a directed network. Connection weights represent the strength of relationships between agents and can be updated through adaptive learning.



\## 4. Machine Learning Component



Synapse AI incorporates a machine-learning-based task classification component.



\*\*Dataset:\*\* SWE-bench Verified



The project uses a working subset of 500 software-engineering issue records for its classification experiments.



The dataset contains information such as:

\- Repository

\- Problem statement

\- Patch

\- Test patch

\- Difficulty



\*\*Machine-learning workflow:\*\*



1\. Load and prepare software-engineering issue records.

2\. Extract textual features using TF-IDF.

3\. Train a multi-label classification model.

4\. Predict relevant task categories.

5\. Use predicted categories to support agent selection.



The task categories include:

\- Bug fixing

\- Feature development

\- Testing

\- Refactoring

\- Performance optimization



The reported multi-label model evaluation achieved approximately 0.69 micro-F1 on its evaluation split.



\## 5. Adaptive Learning



The adaptive learning component updates network connection weights based on feedback.



For example:



\- A successful outcome provides a positive reward.

\- A negative outcome provides a negative reward.

\- The system updates the relevant connection weight.



This allows the network to adjust its routing behaviour based on experiment feedback.



\## 6. Main Features



\- Six specialized AI agents.

\- Machine-learning-based task classification.

\- Automatic agent selection.

\- Multi-agent task coordination.

\- Adaptive connection-weight updates.

\- Agent deactivation and reactivation.

\- Agent recovery and reassignment.

\- Fixed versus adaptive network experiments.

\- Performance monitoring and analytics dashboard.

\- Repository-aware task functionality.



\## 7. Technology Stack



| Component | Technology |

|---|---|

| Backend | Python |

| Backend Framework | FastAPI |

| Frontend | React |

| Frontend Development | Vite |

| Machine Learning | Scikit-learn |

| Text Feature Extraction | TF-IDF |

| Data Processing | Pandas |

| Network Representation | NetworkX |

| API Communication | REST API |



\## 8. Project Structure



```text

SYNAPSE AI PROJECT/

│

├── backend/

│   ├── main.py

│   ├── agents/

│   ├── network/

│   ├── learning/

│   ├── experiments/

│   ├── models/

│   └── requirements.txt

│

├── frontend/

│   ├── src/

│   │   ├── App.jsx

│   │   └── components/

│   ├── package.json

│   └── index.html

│

├── data/

│

├── README.md

└── .gitignore

```



\*Note: This is a logical overview. Adjust folder names to match the actual files in your repository before publishing.\*



\## 9. Installation and Setup



\### Prerequisites



\- Python 3.10 or later

\- Node.js and npm

\- Git



\### Step 1: Clone the Repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd "SYNAPSE AI PROJECT"

```



\### Step 2: Set Up the Backend



```bash

cd backend

python -m venv venv

```



Activate the virtual environment on Windows:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Start the backend:



```bash

python -m uvicorn main:app --reload

```



Backend:



`http://127.0.0.1:8000`



API documentation:



`http://127.0.0.1:8000/docs`



\### Step 3: Set Up the Frontend



Open another terminal:



```bash

cd frontend

npm install

npm run dev

```



Open the frontend URL displayed in the terminal, usually:



`http://localhost:5173`



\## 10. Using the Dashboard



The dashboard provides the following sections:



\- \*\*Command Center:\*\* Overall system status and agent overview.

\- \*\*Agent Laboratory:\*\* Agent management and reassignment.

\- \*\*Learning Laboratory:\*\* Adaptive learning and network weights.

\- \*\*Simulation:\*\* Fixed versus adaptive network experiments.

\- \*\*Research \& Analytics:\*\* System statistics and experiment history.

\- \*\*Experiment Lab:\*\* Experimentation and performance comparison.



\## 11. Experimental Evaluation



The system supports comparisons between fixed and adaptive network configurations.



Example experiment observations from development:



| Experiment | Average Network Weight |

|---|---:|

| Fixed network | 0.7900 |

| Adaptive network — positive rewards | 0.8203 |

| Adaptive network — mixed rewards | 0.7415 |



These results demonstrate that network behaviour changes according to the feedback provided. Adaptive learning does not guarantee improvement in every experiment.



\## 12. Future Improvements



\- Improve task classification performance.

\- Expand the training and evaluation datasets.

\- Introduce more advanced agent-selection strategies.

\- Improve task execution and result validation.

\- Add more comprehensive experiments.

\- Evaluate the system on additional software-engineering benchmarks.



\## 13. Project Information



\*\*Project Name:\*\* Synapse AI  

\*\*Project Type:\*\* Artificial Intelligence / Multi-Agent System  

\*\*Development Approach:\*\* Individual Academic Project  

\*\*University:\*\* Abasyn University Islamabad  

\*\*Program:\*\* BS Artificial Intelligence



\---



\*\*Synapse AI — Intelligent Task Allocation Through Adaptive Multi-Agent Collaboration.\*\*

