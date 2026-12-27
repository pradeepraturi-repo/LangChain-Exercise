
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()


# 1. Define a tool
@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return their sum."""
    return a + b


# 2. Initialize the LLM
llm = init_chat_model(
    model_provider="groq",
    model="openai/gpt-oss-20b"
)


# 3. Create an agent
agent = create_agent(
    model=llm,
    tools=[add_numbers],
    system_prompt="""
    You are a helpful assistant.

    For general questions, answer directly.

    If the user asks you to perform addition,
    use the add_numbers tool.

    After receiving the tool result,
    provide the final answer.
    """
)


# 4. Start a continuous conversation
print("Assistant: Hello! How can I help you?")
print("Type 'goodbye' or 'exit' to end the conversation.\n")


while True:

    # Get user input
    query = input("You: ").strip()

    # Check exit conditions
    if query.lower() in ["goodbye", "bye", "exit", "quit"]:
        print("Assistant: Goodbye! Have a great day.")
        break

    # Ignore empty input
    if not query:
        continue

    # Invoke agent
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })

    # Print response
    print("\nAssistant:", response["messages"][-1].content)
    print()
