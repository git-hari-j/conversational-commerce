from langchain_core.prompts import ChatPromptTemplate
from app.core.llm import get_llm
from app.agents.state import AgentState
from app.tools.shipping import track_shipment

async def fulfillment_agent_node(state: AgentState):
    llm = get_llm()
    tools = [track_shipment]
    llm_with_tools = llm.bind_tools(tools)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Fulfillment Agent. Help users track their shipments."),
        ("placeholder", "{messages}"),
    ])

    chain = prompt | llm_with_tools
    response = await chain.ainvoke({"messages": state["messages"]})
    return {"messages": [response]}
