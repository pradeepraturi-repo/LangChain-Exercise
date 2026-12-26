from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field
import os
from dotenv import load_dotenv
load_dotenv()
# Define Pydantic schema
class Answer(BaseModel):
    topic: str = Field(description="Topic name")
    explanation: str = Field(description="Short explanation")
    example: str = Field(description="A simple example")

# Initialize Gemini
model = ChatGroq( model = "openai/gpt-oss-20b"
    
)

# Enable structured output
structured_model = model.with_structured_output(Answer)

# Invoke model
result = structured_model.invoke(
    "Explain Retrieval Augmented Generation"
)

print(result)
print(f"Topic -----: {result.topic}")
print(f"Explanation------: {result.explanation}")
print(f"Example-----: {result.example}")