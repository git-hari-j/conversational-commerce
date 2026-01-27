from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.graph.graph import graph
from app.core.config import settings
from app.core.observability import setup_observability
from app.core.logging_config import setup_logging
from langchain_core.messages import HumanMessage
import logging
import uuid

# Setup
setup_logging()
setup_observability()

logger = logging.getLogger(__name__)

app = FastAPI(title="Agentic Commerce API", version="1.0.0")

class ChatRequest(BaseModel):
    message: str
    session_id: str
    cart_id: str = None
    user_info: dict = {}

class ChatResponse(BaseModel):
    message: str
    cart_id: str = None

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Prepare state
        initial_state = {
            "messages": [HumanMessage(content=request.message)],
            "cart_id": request.cart_id,
            "user_info": request.user_info
        }

        config = {"configurable": {"thread_id": request.session_id}}

        # Invoke Graph
        # We assume the graph returns the final state
        # In newer LangGraph, ainvoke returns the final state
        final_state = await graph.ainvoke(initial_state, config=config)

        # Extract last message
        messages = final_state.get("messages", [])
        last_message = messages[-1] if messages else None
        response_text = last_message.content if last_message else "I'm sorry, I couldn't process that."

        # Extract cart_id if updated
        final_cart_id = final_state.get("cart_id")

        return ChatResponse(
            message=response_text,
            cart_id=final_cart_id
        )

    except Exception as e:
        logger.error(f"Error processing chat: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "ok"}
