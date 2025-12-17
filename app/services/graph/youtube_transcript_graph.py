from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph, START, END
from app.services.graph.nodes.answer_node import answer_node
from app.services.graph.nodes.retrieve_node import retrieve_node
from app.services.graph.youtube_transcript_graph_state import RAGState

builder = StateGraph(RAGState)

builder.add_node("retrieve",retrieve_node)
builder.add_node("answer", answer_node)

builder.add_edge(START, "retrieve")
builder.add_edge("retrieve", "answer")
builder.add_edge("answer", END)

memory = MemorySaver()
graph =  builder.compile(checkpointer=memory)