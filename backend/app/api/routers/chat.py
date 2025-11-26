from fastapi import APIRouter, Request
from pydantic import BaseModel
from typing import List
from app.models.schemas import Product

router = APIRouter()

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    products: List[Product]

@router.post("/chat", response_model=ChatResponse)
async def chat(request: Request, chat_request: ChatRequest):
    """
    Handles a user's chat message, orchestrates the agent workflow,
    and returns a list of ranked products.
    """
    graph = request.app.state.graph

    inputs = {"original_query": chat_request.query}

    final_state = await graph.ainvoke(inputs)

    return {"products": final_state["ranked_products"]}
