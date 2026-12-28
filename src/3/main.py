from agent import run_agent


def main():

    previous_interaction_id = None

    print("AI Agent Ready!")
    print("Type 'exit' to quit.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() == "exit":
            break

        if not user_input:
            continue

        try:
            answer, previous_interaction_id = run_agent(
                user_input,
                previous_interaction_id
            )

            print("\nAgent:", answer)

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()