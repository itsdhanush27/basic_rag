"""command line demo of the hr assistant."""

"""run with python main.py """

from hr_assistant.pipeline import build_hr_agent, ask

def main():
    print("Building HR agent...")
    agent = build_hr_agent()
    print("HR agent built. You can now ask questions.")


    demo_questions = [
        "What is the company's policy on remote work?",
        "how many vacation days do I get per year?",
        "can i work from home on Fridays?",
        "what is the process for requesting time off?"
        ]


    for question in demo_questions:
        print("="*50)
        print(f"\nQuestion: {question}")        
        print("="*50)
        answer = ask(agent, question)
        print(f"Answer: {answer}")
        print("="*50)


if __name__ == "__main__":
    main()