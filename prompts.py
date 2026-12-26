from langchain_core.prompts import PromptTemplate
#from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()

llm = ChatGoogleGenerativeAI(model ="gemini-3.5-flash", 
                             temperature=0.7, 
                             google_api_key=os.getenv("GOOGLE_API_KEY"))

prompt = PromptTemplate.from_template(
    "Answer the user query in short{query}"
)

# Get dynamic input from user
query = input("Enter a query: ")
format = prompt.format(query =  query)
response = llm.invoke (format)
print(response.text)