from langchain_core.messages import HumanMessage
from app.services.graph.youtube_transcript_graph import graph

async def chat(message: str, thread_id: str) -> str:
        config = {"configurable": {"thread_id": thread_id}}

        result = await graph.ainvoke(
            {"messages": [HumanMessage(content=message)]},
            config
        )

        return result["messages"][-1].content