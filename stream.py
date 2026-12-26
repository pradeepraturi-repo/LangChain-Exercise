from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()

groq_api = os.getenv("GROQ_API_KEY")

llm = ChatGroq (model = "openai/gpt-oss-20b",
                temperature = 0.7,
                groq_api_key=groq_api)

prompt = ChatPromptTemplate.from_messages([
    ("human", "{query}")])

chain = prompt | llm
query = input("Enter a query: ")
# Stream the model response
for chunk in chain.stream(
    {"query": query}
):
    print(chunk.content, end="", flush=True)