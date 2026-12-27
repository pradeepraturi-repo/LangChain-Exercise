
from langchain_groq import ChatGroq
from langchain.tools import tool
from dotenv import load_dotenv
from langchain_core.messages import ToolMessage

load_dotenv()

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

llm_with_tools = llm.bind_tools([add_numbers])

response = llm_with_tools.invoke(
    "You must use the add_numbers tool to calculate 5 + 10. Do not calculate it yourself."
)

print("Content:", response.content)
print("Tool calls:", response.tool_calls)
print("Additional kwargs:", response.additional_kwargs)


# Store the original conversation
messages = [
    {"role": "user", "content": "You must use the add_numbers tool to calculate 5 + 10."},
    response
]

# Execute the requested tool
for tool_call in response.tool_calls:

    if tool_call["name"] == "add_numbers":

        result = add_numbers.invoke(tool_call["args"])

        print("Tool Execution Result:", result)

        # Send tool result back to the conversation
        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
        )

# Ask LLM to generate the final answer
final_response = llm_with_tools.invoke(messages)

print("Final Answer:", final_response.content)
