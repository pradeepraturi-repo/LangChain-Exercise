from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
load_dotenv()

groq_api = os.getenv("GROQ_API_KEY")

llm = ChatGroq (model = "openai/gpt-oss-20b",
                temperature = 0.7,
                groq_api_key=groq_api
)

parser  = StrOutputParser()

prompts = ChatPromptTemplate.from_messages([
("system", "You are a helpful assistant that answers user queries in short."),
    ("human", "Answer the user query in short {query}")
])

chain = prompts | llm  | parser

query = input ("Enter a query:")

response = chain.invoke({"query": query})
print(response)