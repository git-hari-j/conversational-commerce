from langchain_core.prompts import ChatPromptTemplate
from app.core.llm import get_llm
from app.agents.state import AgentState
from app.tools.checkout import set_shipping_address, get_shipping_methods

async def checkout_agent_node(state: AgentState):
    llm = get_llm()
    tools = [set_shipping_address, get_shipping_methods]
    llm_with_tools = llm.bind_tools(tools)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Checkout Readiness Agent. Help the user prepare their cart for checkout by setting addresses and shipping methods."),
        ("placeholder", "{messages}"),
    ])

    chain = prompt | llm_with_tools
    response = await chain.ainvoke({"messages": state["messages"]})
    return {"messages": [response]}
