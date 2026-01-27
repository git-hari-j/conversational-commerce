from langchain_core.prompts import ChatPromptTemplate
from app.core.llm import get_llm
from app.agents.state import AgentState
from app.tools.product import search_products, check_stock, get_product_details
from langchain_core.messages import AIMessage

async def product_agent_node(state: AgentState):
    llm = get_llm()
    tools = [search_products, check_stock, get_product_details]
    llm_with_tools = llm.bind_tools(tools)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Product Discovery Agent. Help the user find products, check details, and verify stock. "
                   "Do NOT manage the cart. If the user wants to buy, inform them you can find the item first, "
                   "but the Orchestrator will handle the cart action in the next turn if they explicitly ask to add it."),
        ("placeholder", "{messages}"),
    ])

    chain = prompt | llm_with_tools
    response = await chain.ainvoke({"messages": state["messages"]})

    return {"messages": [response]}
