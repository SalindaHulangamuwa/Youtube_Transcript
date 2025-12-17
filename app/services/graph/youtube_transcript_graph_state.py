from typing import List, TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages

class RAGState(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages]
    context: str
    all_context: str 
