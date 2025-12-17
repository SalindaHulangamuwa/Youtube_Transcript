import logging
from langchain_core.prompts import ChatPromptTemplate
from app.core.factory import get_llm
from app.services.graph.youtube_transcript_graph_state import RAGState
logger = logging.getLogger(__name__)
llm = get_llm()

async def answer_node(state: RAGState) -> dict:
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Answer ONLY using the information below.\n\n"
            "FULL CONTEXT:\n{all_context}\n\n"
            "RETRIEVED CONTEXT:\n{context}\n"
            "If query is not related to the context, please respond I don't know."
        ),
        ("placeholder", "{messages}")
    ])

    chain = prompt | llm

    response = await chain.ainvoke({
        "context": state["context"],
        "all_context": state["all_context"],
        "messages": state["messages"]
    })

    return {"messages": [response]}
