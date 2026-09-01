"""store chunks embeddings in a vector store FAISS sample."""

import os
from langchain_community.vectorstores import FAISS
from hr_assistant import config
from hr_assistant.embeddings import get_embeddings_model


#build the vector store from the chunks and embeddings
def build_vector_store(chunks):
    embeddings_model = get_embeddings_model()
    return FAISS.from_documents(chunks, embeddings_model)


##### STORE THE VECTOR STORE IN A PERSISTENT STORAGE (DISK) 

###save the vector store to disk
def save_vector_store(vector_store, path:str =config.VECTOR_STORE_PATH)->None:
    """Save the vector store to disk."""
    vector_store.save_local(path)


#load the vector store from disk
def load_vector_store(path:str=config.VECTOR_STORE_PATH):
    """Load the vector store from disk."""
    return FAISS.load_local(path, get_embeddings_model(),allow_dangerous_deserialization=True)


##if the vector store exists, load it, else build it and save it to disk
def vector_store_exists(path:str=config.VECTOR_STORE_PATH)->bool:
    """Check if the vector store exists at the specified path."""
    return os.path.exists(os.path.join(path,"index.faiss"))


#retrieve the vector store from disk
def get_retriver(vector_store,k:int=config.TOP_K_RESULTS):
    """Get the retriever from the vector store and show the top k results."""
    return vector_store.as_retriever(search_kwargs={"k": k})