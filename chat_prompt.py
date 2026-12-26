from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
# from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model ="openai/gpt-oss-20b", 
                             temperature=0.7, 
                             groq_api_key=os.getenv("GROQ_API_KEY"))

# prompt = ChatPromptTemplate.from_messages( [
#     ("system", "You are a helpful assistant that answers user queries in short."),
#     ("human", "Answer the user query in short {query}") ]
# )

# chain = prompt | llm
# # Get dynamic input from user
# query = input("Enter a query: ")
# response = chain.invoke ({"query": query })
# print(response.text)
# # Inspect formatted prompt
# formatted_prompt = prompt.invoke({"query": query})

# print("\nFormatted Prompt:")
# print(formatted_prompt)


from langchain.messages import SystemMessage, HumanMessage
query = input("Enter a query: ")

message = [
    SystemMessage(content="You are a helpful assistant that answers user queries in short."),
    HumanMessage(content=f"Answer the user query in short {query}")
]

response_message = llm.invoke(message)
print("\nResponse message:")
print(response_message.content)