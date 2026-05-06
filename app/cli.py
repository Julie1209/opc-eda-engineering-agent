from src.opc_agent.graph.builder import build_graph





def print_report(result: dict) -> None:

    report = result["result"]



    print("\nDetected Task Type:")

    print(result["input_type"])



    print("\nSummary:")

    print(report.get("summary", ""))



    print("\nEvidence:")

    for item in report.get("evidence", []):

        print(f"- {item}")



    print("\nAnalysis:")

    print(report.get("analysis", ""))



    print("\nRecommendations:")

    for item in report.get("recommendations", []):

        print(f"- {item}")



    print("\nConfidence:")

    print(report.get("confidence", ""))



    if report.get("limitations"):

        print("\nLimitations:")

        print(report["limitations"])





def main():

    agent = build_graph()



    print("AI-Powered OPC / EDA Engineering Assistant")

    print("Type 'exit' to quit.")



    while True:

        user_input = input("\nUser: ")



        if user_input.lower() == "exit":

            break



        result = agent.invoke({

            "user_input": user_input,

            "input_type": None,

            "result": None

        })



        print_report(result)





if __name__ == "__main__":

    main()
