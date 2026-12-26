from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv
load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")
llm = init_chat_model(
    model = "gemini-3.5-flash",
    temperature = 0.7,
    model_provider ="google_genai" 
)

response = llm.invoke("Write a poem about the beauty of nature.")
print(response.text) 
