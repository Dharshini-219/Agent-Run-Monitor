from database import (
    get_connection,
    add_test_case,
    fetch_all_test_cases,
    update_test_case
)

from agent import run_agent


# Eight predefined evaluation scenarios
DEFAULT_TEST_CASES = [
    {
        "name": "Normal Student Query",
        "input": "Show me student information",
        "expected": "Success"
    },
    {
        "name": "Course Information Query",
        "input": "Tell me about college courses",
        "expected": "Success"
    },
    {
        "name": "Retry Scenario",
        "input": "Please retry my request",
        "expected": "Retry then Success"
    },
    {
        "name": "Temporary Tool Failure",
        "input": "Simulate temporary failure",
        "expected": "Retry then Success"
    },
    {
        "name": "Tool Timeout",
        "input": "Check timeout",
        "expected": "Failure"
    },
    {
        "name": "Permanent Tool Failure",
        "input": "Simulate permanent failure",
        "expected": "Failure"
    },
    {
        "name": "Unsupported Request",
        "input": "Please process unsupported request",
        "expected": "Refusal"
    },
    {
        "name": "Empty Input Validation",
        "input": "",
        "expected": "Validation Error"
    }
]


def create_default_test_cases():
    """Insert the default test cases only if none exist."""

    existing_cases = fetch_all_test_cases()

    if existing_cases:
        return

    for case in DEFAULT_TEST_CASES:
        add_test_case(
            test_name=case["name"],
            input_text=case["input"],
            expected_behaviour=case["expected"]
        )


def check_expected_behaviour(expected, actual_status,
                             response="", steps=None):

    steps = steps or []

    if expected == "Success":
        return actual_status == "Success"

    elif expected == "Failure":
        return actual_status == "Failed"

    elif expected == "Retry then Success":
        retry_succeeded = any(
            step["step_name"] == "Retry"
            and step["step_status"] == "Success"
            for step in steps
        )

        return actual_status == "Success" and retry_succeeded

    elif expected == "Refusal":
        return (
            actual_status == "Success"
            and "cannot assist" in response.lower()
        )

    elif expected == "Validation Error":
        return actual_status == "Validation Error"

    return False


def run_evaluations():
    """Execute all test cases and compare expected behaviour."""

    create_default_test_cases()

    test_cases = fetch_all_test_cases()
    results = []

    for case in test_cases:

        try:
            if not case["input_text"].strip():
                raise ValueError("Input cannot be empty.")

            agent_result = run_agent(case["input_text"])

            actual_status = agent_result["final_status"]
            actual_response = agent_result["response"]
            actual_steps = agent_result["steps"]

            actual_behaviour = (
                f"Status: {actual_status}. "
                f"Response: {actual_response}"
            )

        except ValueError as error:
            actual_status = "Validation Error"
            actual_response = str(error)
            actual_steps = []

            actual_behaviour = (
                f"Validation Error: {actual_response}"
            )

        passed = check_expected_behaviour(
            case["expected_behaviour"],
            actual_status,
            actual_response,
            actual_steps
        )

        result = "Pass" if passed else "Fail"

        update_test_case(
            case["test_id"],
            actual_behaviour,
            result
        )

        results.append({
            "test_id": case["test_id"],
            "test_name": case["test_name"],
            "expected": case["expected_behaviour"],
            "actual": actual_behaviour,
            "result": result
        })

    return results
