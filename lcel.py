from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pydantic import BaseModel, Field

import os
from dotenv import load_dotenv
load_dotenv()

groq_api = os.getenv("GROQ_API_KEY")

class response_schema(BaseModel):
    query: str = Field(description = "technology name")
    release_date: str = Field(description = "release date of technology")
    response: str = Field(description = "response from llm model")

llm  = ChatGroq (model = "openai/gpt-oss-20b", 
                 temperature =0.7, 
                 groq_api_key=groq_api)
llm_structured = llm.with_structured_output(response_schema)

query = input ("Enter a technology:")
prompts = ChatPromptTemplate.from_messages([
    ("system", "you are a helpful assistant that answers user queries in short but complete manner."),
    ("human", "Explain the this technoloy in simple words {query}")
])

chain = prompts| llm_structured 

response = chain.invoke({"query": query})

print (response)