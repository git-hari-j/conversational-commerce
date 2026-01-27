from langchain_core.prompts import ChatPromptTemplate
from app.core.llm import get_llm
from app.agents.state import AgentState

async def general_agent_node(state: AgentState):
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant for an e-commerce store. Answer general questions politely. If the user wants to buy something, guide them to ask specifically for products."),
        ("placeholder", "{messages}"),
    ])
    chain = prompt | llm
    response = await chain.ainvoke({"messages": state["messages"]})
    return {"messages": [response]}
