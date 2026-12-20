from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from tools import calculator, get_capital, word_counter, celsius_to_fahrenheit

load_dotenv()

def main():
    """Run the interactive tool-using AI agent."""
    model = ChatOpenAI(
        model="gpt-4.1-mini",
        temperature=0,
    )

    tools = [
        calculator,
        get_capital,
        word_counter,
        celsius_to_fahrenheit,
    ]

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=(
            "You are a helpful AI assistant. Use the available tools when "
            "they are relevant. Do not invent calculation results. "
            "Explain results in simple language."
        ),
    )

    print("Tool-Using AI Agent started!")
    print("Try: Calculate 250 multiplied by 45.")
    print("Type 'exit' to stop.")

    while True:
        query = input("\nYou: ").strip()

        if query.lower() in {"exit", "quit"}:
            print("Agent: Goodbye!")
            break

        if not query:
            continue

        try:
            response = agent.invoke({
                "messages": [{"role": "user", "content": query}]
            })
            print("\nAI Agent:", response["messages"][-1].content)
        except Exception as error:
            print(f"\nError: {error}")
            print("Check your API key, internet connection, and package versions.")

if __name__ == "__main__":
    main()
