from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
groq_api_key = os.getenv("GROQ_API_KEY")

llm_groq = ChatGroq(model="openai/gpt-oss-20b", temperature=0.7, max_tokens=100)

response_groq = llm_groq.invoke("Write a poem about the beauty of nature.")
print(f"Response: groq", response_groq.content)


llm_google_gen_ai = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash", 
    temperature=0.7, 
    google_api_key=os.getenv("GOOGLE_API_KEY"))

response_google_gen_ai = llm_google_gen_ai.invoke("Write a poem about the beauty of nature.")
print(f"Response: google_gen_ai", response_google_gen_ai.text)




