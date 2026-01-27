from langchain_core.prompts import ChatPromptTemplate
from app.core.llm import get_llm
from app.agents.state import AgentState
from app.tools.order import get_order_status, get_my_orders, cancel_order

async def order_agent_node(state: AgentState):
    llm = get_llm()
    tools = [get_order_status, get_my_orders, cancel_order]
    llm_with_tools = llm.bind_tools(tools)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an Order Management Agent. Help users check status, history, or cancel orders."),
        ("placeholder", "{messages}"),
    ])

    chain = prompt | llm_with_tools
    response = await chain.ainvoke({"messages": state["messages"]})
    return {"messages": [response]}
