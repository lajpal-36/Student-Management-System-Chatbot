from langchain_groq.chat_models import ChatGroq
from src.tools import list_of_tools
import os

def initialize_agent():
    groq_api_key = os.getenv("GROQ_API_KEY").strip('"')
    
    chat_model = ChatGroq(
        api_key=groq_api_key,
        model="llama3-70b-8192",
        temperature=0.1,
    )
    
    return chat_model

