import os
from graph import build_graph


def main():
    
    app = build_graph()

    #Define a test contract with intentionally bad terms
    sample_contract = """
    1. Services: The vendor will provide software development services as outlined in Appendix A.
    
    2. Liability: The vendor's liability is completely unlimited for any bugs, delays, or issues found in the software indefinitely.
    
    3. Data Security: The vendor will notify the client of any data breaches within 14 days of discovery.
    """

    initial_state = {
        "contract_text": sample_contract,
        "user_query": "Check liability caps and data breach notification windows against standard company policy.",
        "extracted_clauses": [],
        "retrieved_precedents": [],
        "identified_risks": [],
        "final_report": ""
    }


    print("\nStarting Legal Review Workflow...\n")
    final_state = app.invoke(initial_state)


    print("\n" + "="*50 + "\n")
    print(final_state["final_report"])
    print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    if not os.environ.get("OPENAI_API_KEY"):
        print("Error: Please set your OPENAI_API_KEY environment variable before running.")
    else:
        main()