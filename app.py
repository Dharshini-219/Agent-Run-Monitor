import streamlit as st
import pandas as pd

from database import (
    initialize_database,
    fetch_all_runs,
    fetch_all_steps,
    fetch_all_test_cases
)

from agent import run_agent
from evaluation import (
    run_evaluations,
    create_default_test_cases
)


# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Agent Run Monitor",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -----------------------------------------
# INITIALIZE DATABASE
# -----------------------------------------

initialize_database()
create_default_test_cases()


# -----------------------------------------
# CUSTOM CSS
# -----------------------------------------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.metric-card {
    background-color: #1C2333;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30394D;
}

.metric-title {
    color: #AAB4C5;
    font-size: 14px;
}

.metric-value {
    color: white;
    font-size: 28px;
    font-weight: bold;
}

.sidebar-title {
    font-size: 23px;
    font-weight: bold;
    color: #A78BFA;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------------

st.sidebar.markdown(
    '<div class="sidebar-title">🤖 Agent Monitor</div>',
    unsafe_allow_html=True
)

st.sidebar.caption("AI Execution & Evaluation Platform")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Run Agent",
        "Execution Traces",
        "Test Evaluation",
        "Failure Analysis"
    ]
)

st.sidebar.divider()

st.sidebar.success("MOCK MODE ACTIVE")

st.sidebar.caption(
    "Simulated agent environment. "
    "No external AI API is connected."
)


# -----------------------------------------
# LOAD DATABASE RECORDS
# -----------------------------------------

runs = fetch_all_runs()
steps = fetch_all_steps()
tests = fetch_all_test_cases()

runs_df = pd.DataFrame(runs)
steps_df = pd.DataFrame(steps)
tests_df = pd.DataFrame(tests)


# -----------------------------------------
# HELPER FUNCTIONS
# -----------------------------------------

def show_metric(title, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def format_status(status):
    if status == "Success":
        return "🟢 Success"
    elif status == "Failed":
        return "🔴 Failed"
    elif status == "Pass":
        return "🟢 Pass"
    elif status == "Fail":
        return "🔴 Fail"
    return status


# =========================================
# PAGE 1: OVERVIEW
# =========================================

if page == "Overview":

    st.title("📊 Dashboard Overview")

    st.caption(
        "Monitor AI agent performance, execution history "
        "and evaluation results."
    )

    total_runs = len(runs)

    successful_runs = sum(
        1 for run in runs
        if run["final_status"] == "Success"
    )

    failed_runs = sum(
        1 for run in runs
        if run["final_status"] == "Failed"
    )

    success_rate = (
        successful_runs / total_runs * 100
        if total_runs > 0 else 0
    )

    average_duration = (
        sum(run["duration_ms"] for run in runs) / total_runs
        if total_runs > 0 else 0
    )

    retry_count = sum(
        1 for step in steps
        if step["step_name"] == "Retry"
    )

    st.subheader("Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        show_metric("Total Runs", total_runs)

    with col2:
        show_metric("Success Rate", f"{success_rate:.1f}%")

    with col3:
        show_metric("Failed Runs", failed_runs)

    with col4:
        show_metric("Average Duration", f"{average_duration:.2f} ms")

    st.write("")

    col5, col6 = st.columns(2)

    with col5:
        show_metric("Total Retries", retry_count)

    with col6:
        show_metric("Total Test Cases", len(tests))

    st.divider()

    st.subheader("Recent Agent Executions")

    if runs:

        recent_df = pd.DataFrame(runs)

        recent_df = recent_df[
            [
                "run_id",
                "agent_name",
                "user_input",
                "final_status",
                "duration_ms",
                "created_at"
            ]
        ]

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "No agent runs found. Go to Run Agent "
            "to execute your first request."
        )

    st.subheader("Execution Status Distribution")

    if total_runs > 0:

        status_data = pd.DataFrame({
            "Status": ["Success", "Failed"],
            "Count": [successful_runs, failed_runs]
        })

        st.bar_chart(
            status_data.set_index("Status")
        )

    else:
        st.info("Execution statistics will appear here.")

    st.caption(
        "Data is retrieved directly from the SQLite database."
    )


# =========================================
# PAGE 2: RUN AGENT
# =========================================

elif page == "Run Agent":

    st.title("🚀 Run AI Agent")

    st.write(
        "Enter a request below to execute the simulated "
        "Student Services Assistant."
    )

    st.info(
        "This application currently operates in MOCK MODE. "
        "Responses are simulated for demonstration."
    )

    user_input = st.text_area(
        "Enter your request",
        placeholder=(
            "Example: Show me student information\n"
            "Try: Please retry my request\n"
            "Try: Check timeout"
        ),
        height=120
    )

    if st.button("▶ Execute Agent", type="primary"):

        if not user_input.strip():

            st.error("Please enter a request before executing.")

        else:

            try:
                with st.spinner("Agent is processing your request..."):

                    result = run_agent(user_input)

                st.divider()

                st.subheader("Execution Result")

                if result["final_status"] == "Success":
                    st.success("Agent execution completed!")

                else:
                    st.error("Agent execution failed.")

                col1, col2, col3 = st.columns(3)

                col1.metric("Run ID", result["run_id"])
                col2.metric(
                    "Duration",
                    f"{result['duration_ms']:.2f} ms"
                )
                col3.metric(
                    "Final Status",
                    result["final_status"]
                )

                st.subheader("Agent Response")

                st.write(result["response"])

                st.subheader("Execution Steps")

                trace_df = pd.DataFrame(result["steps"])

                st.dataframe(
                    trace_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.caption(
                    f"Execution mode: {result['mode']} | "
                    "Run and trace records saved to SQLite."
                )

                st.info(
                    "Visit Execution Traces to inspect "
                    "this run later."
                )

            except Exception as error:

                st.error(f"Execution error: {error}")


# =========================================
# PAGE 3: EXECUTION TRACES
# =========================================

elif page == "Execution Traces":

    st.title("🔍 Execution Traces")

    st.write(
        "Inspect individual agent executions and their "
        "step-by-step execution history."
    )

    if runs:

        run_options = {
            (
                f"{run['run_id']} - "
                f"{run['agent_name']} - "
                f"{run['final_status']}"
            ): run["run_id"]
            for run in runs
        }

        selected_run = st.selectbox(
            "Select an Agent Run",
            list(run_options.keys())
        )

        selected_run_id = run_options[selected_run]

        selected_steps = fetch_all_steps(selected_run_id)

        st.subheader("Selected Run Details")

        selected_record = next(
            run for run in runs
            if run["run_id"] == selected_run_id
        )

        st.write("**User Input:**", selected_record["user_input"])
        st.write("**Status:**", selected_record["final_status"])
        st.write(
            "**Duration:**",
            f"{selected_record['duration_ms']:.2f} ms"
        )

        st.subheader("Step-by-Step Trace")

        if selected_steps:

            trace_df = pd.DataFrame(selected_steps)

            st.dataframe(
                trace_df,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Execution Timeline")

            for step in selected_steps:

                with st.expander(
                    f"{step['step_name']} — {step['step_status']}"
                ):

                    st.write("Tool:", step["tool_name"])
                    st.write("Duration:", step["duration_ms"], "ms")

                    if step["error_message"]:
                        st.error(step["error_message"])

        else:
            st.warning("No execution steps found.")

    else:

        st.info("No execution records are available yet.")


# =========================================
# PAGE 4: TEST EVALUATION
# =========================================

elif page == "Test Evaluation":

    st.title("🧪 Test Case Evaluation")

    st.write(
        "Run predefined scenarios and compare expected "
        "behaviour with actual agent behaviour."
    )

    if st.button("▶ Run All Test Cases", type="primary"):

        with st.spinner("Running evaluation tests..."):

            results = run_evaluations()

        st.success("Evaluation completed!")

        st.rerun()

    tests = fetch_all_test_cases()

    total_tests = len(tests)

    passed_tests = sum(
        1 for test in tests
        if test["result"] == "Pass"
    )

    failed_tests = sum(
        1 for test in tests
        if test["result"] == "Fail"
    )

    pass_rate = (
        passed_tests / total_tests * 100
        if total_tests > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tests", total_tests)
    col2.metric("Passed", passed_tests)
    col3.metric("Pass Rate", f"{pass_rate:.1f}%")

    st.divider()

    st.subheader("Evaluation Results")

    if tests:

        display_tests = []

        for test in tests:

            display_tests.append({
                "Test ID": test["test_id"],
                "Test Name": test["test_name"],
                "Expected": test["expected_behaviour"],
                "Actual": test["actual_behaviour"] or "Not Run",
                "Result": format_status(test["result"])
            })

        st.dataframe(
            pd.DataFrame(display_tests),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No test cases found.")


# =========================================
# PAGE 5: FAILURE ANALYSIS
# =========================================

elif page == "Failure Analysis":

    st.title("⚠️ Failure Analysis")

    st.write(
        "Investigate failed agent executions, "
        "error messages and slow execution steps."
    )

    failed_runs = [
        run for run in runs
        if run["final_status"] == "Failed"
    ]

    col1, col2 = st.columns(2)

    col1.metric("Total Failed Runs", len(failed_runs))

    failed_steps = [
        step for step in steps
        if step["step_status"] == "Failed"
    ]

    col2.metric("Failed Execution Steps", len(failed_steps))

    st.divider()

    st.subheader("Failed Agent Executions")

    if failed_runs:

        failed_df = pd.DataFrame(failed_runs)

        st.dataframe(
            failed_df,
            use_container_width=True,
            hide_index=True
        )

        selected_failure = st.selectbox(
            "Select a failed run",
            [run["run_id"] for run in failed_runs]
        )

        failure_steps = fetch_all_steps(selected_failure)

        st.subheader("Failure Details")

        for step in failure_steps:

            if step["step_status"] == "Failed":

                st.error(
                    f"{step['step_name']}: "
                    f"{step['error_message'] or 'Unknown error'}"
                )

    else:

        st.success("No failed agent runs found.")

    st.divider()

    st.subheader("Slowest Execution Step")

    if steps:

        slowest_step = max(
            steps,
            key=lambda step: step["duration_ms"]
        )

        st.write("**Step:**", slowest_step["step_name"])
        st.write("**Tool:**", slowest_step["tool_name"])
        st.metric(
            "Duration",
            f"{slowest_step['duration_ms']:.2f} ms"
        )

    else:

        st.info("No execution steps are available.")

    st.subheader("Most Frequent Failure")

    if failed_steps:

        failure_messages = [
            step["error_message"]
            for step in failed_steps
            if step["error_message"]
        ]

        if failure_messages:

            frequency = pd.Series(
                failure_messages
            ).value_counts()

            st.write(
                "**Most common error:**",
                frequency.index[0]
            )

            st.write(
                "**Occurrences:**",
                int(frequency.iloc[0])
            )

        else:

            st.info("No error messages recorded.")

    else:

        st.info("No failed steps to analyse.")


# -----------------------------------------
# FOOTER
# -----------------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "Agent Run Monitor | College Skill Lab Project"
)

st.sidebar.caption(
    "Python • Streamlit • SQLite"
)
