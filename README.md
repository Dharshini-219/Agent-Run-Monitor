# Agent Run Monitor and Evaluation Dashboard

## 1. Project Overview

The **Agent Run Monitor and Evaluation Dashboard** is a Python-based application developed to monitor and evaluate AI agent executions.

The application records agent runs, tracks individual execution steps, calculates performance metrics, evaluates predefined test cases and analyses execution failures.

It uses a simulated AI agent in Mock Mode, allowing the application to demonstrate its monitoring and evaluation features without requiring an external AI API.

## 2. Objectives

- Monitor AI agent executions.
- Record detailed execution traces.
- Calculate operational performance metrics.
- Evaluate agent behaviour using predefined test cases.
- Identify failed executions and error details.
- Store execution records using an SQLite database.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.10+ | Application development |
| Streamlit | Dashboard interface |
| SQLite | Database management |
| Pandas | Data processing and display |
| Git | Version control |
| Visual Studio Code | Development environment |

## 4. Features Implemented

### Dashboard Overview
Displays total agent runs, success rate, failed runs, average execution duration, retry count and total test cases.

### Run Agent
Accepts user requests and executes the simulated Student Services Assistant. Displays the response, execution status and trace details.

### Execution Traces
Displays individual execution steps, tool names, execution status, duration and error messages.

### Test Evaluation
Provides eight predefined test cases and compares expected behaviour with actual behaviour.

### Failure Analysis
Displays failed executions, error details, the slowest execution step and the most frequent failure message.

## 5. Project Structure

```text
Agent_Run_Monitor/
│
├── app.py
├── database.py
├── agent.py
├── evaluation.py
├── seed_data.py
├── agent_monitor.db
├── requirements.txt
├── README.md
├── .gitignore
│
├── prompts/
│   └── prompt_history.txt
│
├── screenshots/
│
├── docs/
│
└── venv/
```

Note: The database file and virtual environment are generated locally and are excluded from GitHub.

## 6. Database Design

The application uses SQLite with the database filename `agent_monitor.db`.

Three tables are implemented:

**agent_runs**

Stores run ID, agent name, user input, final status, execution duration, estimated cost and creation timestamp.

**run_steps**

Stores individual execution steps, tool names, step status, duration and error messages. Each step is associated with its corresponding agent run.

**test_cases**

Stores test names, input text, expected behaviour, actual behaviour and evaluation result.

## 7. Installation and Setup

### Prerequisites

- Python 3.10 or above
- Visual Studio Code
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/Dharshini-219/Agent-Run-Monitor
cd Agent_Run_Monitor
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Initialize the database

```bash
python -c "from database import initialize_database; initialize_database()"
```

### Step 6: Generate sample data

```bash
python seed_data.py
```

The application creates the required database records and sample execution traces.

### Step 7: Run the application

```bash
streamlit run app.py
```

The application will open in your browser, normally at:

```text
http://localhost:8501
```

## 8. Testing Performed

Eight predefined test scenarios are included:

1. Normal Student Query
2. Course Information Query
3. Retry Scenario
4. Temporary Tool Failure
5. Tool Timeout
6. Permanent Tool Failure
7. Unsupported Request
8. Empty Input Validation

The evaluation engine compares expected and actual behaviour and stores Pass or Fail results in the SQLite database.

## 9. Mock Mode and Limitations

The application currently uses a simulated AI agent rather than a live external language model.

- Agent responses are predefined simulated responses.
- Execution duration is measured during local execution.
- Estimated cost is set to zero in Mock Mode.
- Tool failures and retries are simulated for demonstration.
- No real student information system or college service is connected.

A future version can integrate a real language model endpoint, secure API configuration, additional evaluation methods and more detailed observability features.

## 10. Learning Outcomes

Through this project, the following concepts were practised:

- Python application development.
- Streamlit dashboard creation.
- SQLite database design and operations.
- Modular programming.
- AI-assisted software development.
- Execution monitoring and performance metrics.
- Test-case evaluation and error handling.
- Git-based version control.

## 11. Conclusion

The Agent Run Monitor and Evaluation Dashboard provides a lightweight monitoring and evaluation environment for simulated AI agent executions.

It demonstrates how execution records, individual traces, performance metrics, test results and failure information can be organised in a single dashboard using Python, Streamlit and SQLite.

The project provides a foundation for understanding AI agent observability and evaluation workflows.