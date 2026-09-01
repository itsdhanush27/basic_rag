"""connect to LLM and provide a simple interface for HR assistant"""


from langchain_groq import ChatGroq
from hr_assistant import config

def get_llm():
    return ChatGroq(
        model_name=config.LLM_MODEL_NAME,
        temperature=0
        )