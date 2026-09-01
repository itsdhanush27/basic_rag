"""wire all the components together into a single pipeline.
    This is single entry point to main.py (CLI) and app.py(streamlit) to run the app.
    This is the main pipeline that will be used to run the app. 

"""

from hr_assistant import config
from hr_assistant.document_loader import load_document
from hr_assistant.splitter import split_into_chunks
from hr_assistant.llm import get_llm
from hr_assistant.agent import create_hr_agent
from hr_assistant.tools import create_search_tool
from hr_assistant.vector_store import (
    build_vector_store,
    get_retriver,
    load_vector_store,
    save_vector_store,
    vector_store_exists
)

def build_vector_store_for_document(file_path:str= config.DATA_FILE_PATH):
    """load+spilt+build+save the vector store for the document."""
    if vector_store_exists():
        print("Vector store already exists. Loading from disk...")
        return load_vector_store()
    print("Vector store does not exist. Building from document...")

    document = load_document(file_path)
    chunks=split_into_chunks(document)
    print(f" loaded'{file_path}' ,Number of chunks created: {len(chunks)}")

    vector_store=build_vector_store(chunks)
    save_vector_store(vector_store)
    print(f"Vector store built. Saved to disk at '{config.VECTOR_STORE_PATH}'...")
    return vector_store


def build_hr_agent(file_path:str=config.DATA_FILE_PATH):
    """build the HR agent from the document."""
    vector_store=build_vector_store_for_document(file_path)
    retriever=get_retriver(vector_store)
    search_tool=create_search_tool(retriever)
    llm=get_llm()
    agent=create_hr_agent(llm,[search_tool])
    return agent 


def ask(agent, question:str):
    """ask the agent a question and return the answer."""
    response=agent.invoke({"messages": [{"role": "user", "content": question}]})
    return response["messages"][-1].content