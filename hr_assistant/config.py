"""  All the setting for the app live here , in one place """

import os 
from dotenv import load_dotenv

load_dotenv()

#Env var/ secret keys

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
JINA_API_KEY=os.getenv("JINA_API_KEY")


###define path for the app to store the data and other files
DATA_FILE_PATH=os.path.join("data","hr_policy.txt")


##vector stores
#in memory vector store(session based)--storing in memory (ingesting the data in memory)
#persistent vector store--storing in folder (ingesting the data in folder)
#cloud memory vector store--storing in cloud (ingesting the data in cloud)



VECTOR_STORE_PATH=os.path.join("data","faiss_index") 


#Models

##LLM and embedding models

LLM_MODEL_NAME="openai/gpt-oss-20b"

EMBEDDING_MODEL_NAME= "jina-embeddings-v2-base-en"

#chunk/text splitting parameters

CHUNK_SIZE=500
CHUNK_OVERLAP=50

#RETRIVAL RESULTS
TOP_K_RESULTS=3


##SYSTEM INSTRUCTIONS
SYSTEM_PROMPT=("you are a friendly HR assistant, you will answer the questions related to HR policies and procedures. You will answer the questions in a friendly and professional manner. You will not answer any questions that are not related to HR policies and procedures. If you do not know the answer to a question, you will say 'I am sorry, I do not know the answer to that question.'")


##check api keys

def check_api_keys():

    '''' stop early with the clear message if the api keys are not set in the environment variables'''
    if not GROQ_API_KEY:
        raise ValueError("missing GROQ_API_KEY in the environment variables.")
    if not JINA_API_KEY:
        raise ValueError("missing JINA_API_KEY in the environment variables.")