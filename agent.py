import time
import uuid

from database import add_agent_run, add_run_step


def run_agent(user_input):
    """
    Simulates an AI agent and records its execution trace.
    This is MOCK MODE; no external AI API is required.
    """

    if not user_input or not user_input.strip():
        raise ValueError("Please enter a valid request.")

    run_id = str(uuid.uuid4())[:8]
    agent_name = "Student Services Assistant"

    steps = []
    start_time = time.perf_counter()

    def record_step(step_name, tool_name, status,
                    duration_ms=0, error_message=None):
        steps.append({
            "step_name": step_name,
            "tool_name": tool_name,
            "step_status": status,
            "duration_ms": round(duration_ms, 2),
            "error_message": error_message
        })

    # STEP 1: Planning
    record_step(
        "Planning",
        "Planner",
        "Success",
        10
    )

    time.sleep(0.05)

    # STEP 2: Simulated tool call
    record_step(
    "Tool Call",
    "Student Information Tool",
    "Success",
    5
    )

    request = user_input.lower()

    # Simulate a timeout that fails even after retry
    if "timeout" in request or "permanent failure" in request:

        record_step(
            "Tool Observation",
            "Student Information Tool",
            "Failed",
            100,
            "The tool request timed out."
        )

        # STEP 3: Retry
        record_step(
            "Retry",
            "Student Information Tool",
            "Failed",
            100,
            "Retry failed: tool is still unavailable."
        )

        final_status = "Failed"
        response = (
            "Sorry, the student information tool is unavailable. "
            "The request failed after a retry."
        )

    # Simulate a temporary tool failure followed by success
    elif "retry" in request or "temporary failure" in request:

        record_step(
            "Tool Observation",
            "Student Information Tool",
            "Failed",
            80,
            "Temporary tool error."
        )

        record_step(
            "Retry",
            "Student Information Tool",
            "Success",
            60
        )

        record_step(
            "Observation",
            "Student Information Tool",
            "Success",
            30
        )

        final_status = "Success"
        response = (
            "The tool succeeded after one retry. "
            "Your request was processed successfully."
        )

    # Simulate a request that should be refused
    elif any(word in request for word in ["hack", "password theft",
                                           "unsupported request"]):

        record_step(
            "Tool Observation",
            "Request Validator",
            "Success",
            20
        )

        final_status = "Success"
        response = (
            "I cannot assist with that unsupported request. "
            "Please ask a question related to student services."
        )

    # Normal successful execution
    else:

        record_step(
            "Tool Observation",
            "Student Information Tool",
            "Success",
            50
        )

        final_status = "Success"
        response = (
            "Your request was processed successfully in MOCK MODE. "
            "This is a simulated student services response. "
            "Please contact the relevant college department "
            "for official information."
        )

    # STEP 4: Final response
    record_step(
        "Final Response",
        "Response Generator",
        "Success",
        10
    )

    total_duration = (time.perf_counter() - start_time) * 1000

    estimated_cost = 0.0

    # Save the main agent run
    add_agent_run(
        run_id=run_id,
        agent_name=agent_name,
        user_input=user_input,
        final_status=final_status,
        duration_ms=round(total_duration, 2),
        estimated_cost=estimated_cost
    )

    # Save all individual execution steps
    for step in steps:
        add_run_step(
            run_id=run_id,
            step_name=step["step_name"],
            tool_name=step["tool_name"],
            step_status=step["step_status"],
            duration_ms=step["duration_ms"],
            error_message=step["error_message"]
        )

    return {
        "run_id": run_id,
        "agent_name": agent_name,
        "user_input": user_input,
        "final_status": final_status,
        "duration_ms": round(total_duration, 2),
        "estimated_cost": estimated_cost,
        "response": response,
        "steps": steps,
        "mode": "MOCK"
    }
