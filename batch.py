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
query = [
    "Explain Python in simple words.",
    "Explain PySpark in simple words.",
    "Explain LangChain in simple words."
]
# Stream the model response
responses = chain.batch([{"query": q} for q in query])
for question, response in zip(query, responses):
    print("Question:", question)
    print("Answer:", response.content)
    print("-" * 50)