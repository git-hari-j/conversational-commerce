from langchain_core.prompts import ChatPromptTemplate
from app.core.llm import get_llm
from app.agents.state import AgentState
from app.tools.cart import add_to_cart, get_cart, update_cart_item, remove_cart_item, create_empty_cart
from langchain_core.messages import AIMessage, ToolMessage
import json

async def cart_agent_node(state: AgentState):
    llm = get_llm()
    tools = [add_to_cart, get_cart, update_cart_item, remove_cart_item, create_empty_cart]
    llm_with_tools = llm.bind_tools(tools)

    # Check if we just came back from a create_empty_cart tool call
    new_cart_id = None
    if state["messages"]:
        last_msg = state["messages"][-1]
        if isinstance(last_msg, ToolMessage) and last_msg.name == "create_empty_cart":
            # The tool returns the cart ID string
            new_cart_id = last_msg.content.strip('"').strip("'")

    # Retrieve cart_id from state, or use the new one
    current_cart_id = new_cart_id if new_cart_id else state.get("cart_id")

    cart_id_instruction = ""
    if not current_cart_id:
        cart_id_instruction = "You do not have a cart ID yet. Call create_empty_cart() first if you need to perform actions."
    else:
        cart_id_instruction = f"Your Current Cart ID is: {current_cart_id}. Use this for all cart operations."

    system_prompt = f"""You are a Cart Management Agent. Manage the user's shopping cart.
    {cart_id_instruction}

    Rules:
    - Always use the provided tools.
    - If adding an item, the tool will enforce stock checks.
    - If the user asks to checkout, do not do it. Just confirm the cart contents.
    """

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("placeholder", "{messages}"),
    ])

    chain = prompt | llm_with_tools
    response = await chain.ainvoke({"messages": state["messages"]})

    result = {"messages": [response]}
    if new_cart_id:
        result["cart_id"] = new_cart_id

    return result
