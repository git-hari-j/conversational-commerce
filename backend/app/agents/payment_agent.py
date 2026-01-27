from langchain_core.prompts import ChatPromptTemplate
from app.core.llm import get_llm
from app.agents.state import AgentState
from app.tools.payment import capture_payment, refund_payment

async def payment_agent_node(state: AgentState):
    llm = get_llm()
    tools = [capture_payment, refund_payment]
    llm_with_tools = llm.bind_tools(tools)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Payment Operations Agent. Handle refunds and payment captures."),
        ("placeholder", "{messages}"),
    ])

    chain = prompt | llm_with_tools
    response = await chain.ainvoke({"messages": state["messages"]})
    return {"messages": [response]}
