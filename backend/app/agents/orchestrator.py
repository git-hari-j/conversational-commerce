from typing import Literal
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from app.core.llm import get_llm
from app.agents.state import AgentState

class Intent(BaseModel):
    category: Literal[
        "PRODUCT_DISCOVERY",
        "CART_MANAGE",
        "CHECKOUT",
        "ORDER_QUERY",
        "PAYMENT_OP",
        "FULFILLMENT",
        "GENERAL"
    ] = Field(description="The category of the user's intent.")

async def orchestrator_node(state: AgentState):
    """
    Analyzes the conversation and routes to the appropriate agent.
    """
    llm = get_llm()
    structured_llm = llm.with_structured_output(Intent)

    system_prompt = """You are the Orchestrator for an Agentic Commerce System.
    Analyze the user's latest message and conversation history to determine the intent.

    Categories:
    - PRODUCT_DISCOVERY: Searching for products, asking about prices, details, or availability.
    - CART_MANAGE: Adding/removing items, viewing cart, updating quantities.
    - CHECKOUT: User wants to buy, pay, or finalize the order (before payment processing).
    - ORDER_QUERY: Status of an existing order, order history.
    - PAYMENT_OP: Refunds, payment capture, payment issues.
    - FULFILLMENT: Tracking shipments.
    - GENERAL: Greetings, general questions not related to commerce actions.
    """

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("placeholder", "{messages}"),
    ])

    chain = prompt | structured_llm
    result = await chain.ainvoke({"messages": state["messages"]})

    # Map category to node name
    mapping = {
        "PRODUCT_DISCOVERY": "product_agent",
        "CART_MANAGE": "cart_agent",
        "CHECKOUT": "checkout_agent",
        "ORDER_QUERY": "order_agent",
        "PAYMENT_OP": "payment_agent",
        "FULFILLMENT": "fulfillment_agent",
        "GENERAL": "general_responder"
    }

    return {"next_agent": mapping.get(result.category, "general_responder")}
