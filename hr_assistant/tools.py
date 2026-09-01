"""wrap the retriver function to make it easier to use."""

from re import search

from langchain.tools import tool

def create_search_tool(retriever):
    """Create a tool for the retriever."""
    @tool
    def search_hr_policy(question: str)->str:
        """Search the vector store for the given question and return the top k results."""
        matching_chunks= retriever.invoke(question)
        return "\n\n".join([chunk.page_content for chunk in matching_chunks])
    return search_hr_policy
