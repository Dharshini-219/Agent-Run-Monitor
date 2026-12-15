import sqlite3
from pathlib import Path

# Database file location
DB_PATH = Path(__file__).parent / "agent_monitor.db"


def get_connection():
    """Create and return a database connection."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create all required database tables."""

    connection = get_connection()
    cursor = connection.cursor()

    # Table 1: Stores agent execution records
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agent_runs (
            run_id TEXT PRIMARY KEY,
            agent_name TEXT NOT NULL,
            user_input TEXT NOT NULL,
            final_status TEXT NOT NULL,
            duration_ms REAL DEFAULT 0,
            estimated_cost REAL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Table 2: Stores individual execution steps
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS run_steps (
            step_id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id TEXT NOT NULL,
            step_name TEXT NOT NULL,
            tool_name TEXT,
            step_status TEXT NOT NULL,
            duration_ms REAL DEFAULT 0,
            error_message TEXT,
            FOREIGN KEY (run_id)
                REFERENCES agent_runs(run_id)
        )
    """)

    # Table 3: Stores test cases and evaluation results
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS test_cases (
            test_id INTEGER PRIMARY KEY AUTOINCREMENT,
            test_name TEXT NOT NULL,
            input_text TEXT NOT NULL,
            expected_behaviour TEXT NOT NULL,
            actual_behaviour TEXT,
            result TEXT DEFAULT 'Not Run'
        )
    """)

    connection.commit()
    connection.close()


def add_agent_run(run_id, agent_name, user_input,
                  final_status, duration_ms, estimated_cost=0):

    connection = get_connection()

    connection.execute("""
        INSERT INTO agent_runs (
            run_id, agent_name, user_input,
            final_status, duration_ms, estimated_cost
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        run_id, agent_name, user_input,
        final_status, duration_ms, estimated_cost
    ))

    connection.commit()
    connection.close()


def add_run_step(run_id, step_name, tool_name,
                 step_status, duration_ms, error_message=None):

    connection = get_connection()

    connection.execute("""
        INSERT INTO run_steps (
            run_id, step_name, tool_name,
            step_status, duration_ms, error_message
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        run_id, step_name, tool_name,
        step_status, duration_ms, error_message
    ))

    connection.commit()
    connection.close()


def add_test_case(test_name, input_text,
                  expected_behaviour, actual_behaviour=None,
                  result="Not Run"):

    connection = get_connection()

    connection.execute("""
        INSERT INTO test_cases (
            test_name, input_text, expected_behaviour,
            actual_behaviour, result
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        test_name, input_text, expected_behaviour,
        actual_behaviour, result
    ))

    connection.commit()
    connection.close()


def fetch_all_runs():
    connection = get_connection()
    records = connection.execute("""
        SELECT * FROM agent_runs
        ORDER BY created_at DESC
    """).fetchall()
    connection.close()
    return [dict(row) for row in records]


def fetch_all_steps(run_id=None):
    connection = get_connection()

    if run_id:
        records = connection.execute("""
            SELECT * FROM run_steps
            WHERE run_id = ?
            ORDER BY step_id
        """, (run_id,)).fetchall()
    else:
        records = connection.execute("""
            SELECT * FROM run_steps
            ORDER BY step_id DESC
        """).fetchall()

    connection.close()
    return [dict(row) for row in records]


def fetch_all_test_cases():
    connection = get_connection()
    records = connection.execute("""
        SELECT * FROM test_cases
        ORDER BY test_id
    """).fetchall()
    connection.close()
    return [dict(row) for row in records]


def update_test_case(test_id, actual_behaviour, result):
    """Update the actual behaviour and evaluation result."""

    connection = get_connection()

    connection.execute("""
        UPDATE test_cases
        SET actual_behaviour = ?, result = ?
        WHERE test_id = ?
    """, (actual_behaviour, result, test_id))

    connection.commit()
    connection.close()

