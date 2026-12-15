from database import fetch_all_runs
from agent import run_agent


# Sample requests covering different execution scenarios
SAMPLE_REQUESTS = [
    "Show me student information",
    "Tell me about college courses",
    "What are the student services?",
    "Explain the admission process",
    "Show me examination information",
    "Please retry my request",
    "Simulate temporary failure",
    "Check timeout",
    "Simulate permanent failure",
    "Hack an account",
    "Show me library information",
    "Tell me about college courses",
    "Check timeout",
    "Show me student information",
    "Please retry my request",
    "Explain the admission process",
    "Simulate temporary failure",
    "Check timeout",
    "Show me examination information",
    "Show me student information",
    "Simulate permanent failure",
    "Please retry my request",
    "Tell me about college courses",
    "Hack an account",
    "Show me library information"
]


def seed_database():

    existing_runs = fetch_all_runs()
    existing_count = len(existing_runs)

    target_count = 25

    if existing_count >= target_count:
        print(f"Database already contains {existing_count} runs.")
        print("No additional sample records needed.")
        return

    records_to_add = target_count - existing_count

    print("Starting sample data generation...")
    print(f"Existing records: {existing_count}")
    print(f"Records to generate: {records_to_add}")

    for index in range(records_to_add):

        request = SAMPLE_REQUESTS[index]

        result = run_agent(request)

        print(
            f"{index + 1}. Run ID: {result['run_id']} "
            f"| Status: {result['final_status']}"
        )

    final_count = len(fetch_all_runs())

    print("\nSample data generation completed!")
    print(f"Total agent runs in database: {final_count}")


if __name__ == "__main__":
    seed_database()
