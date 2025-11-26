from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.core.llm_client import get_llm_client

def get_query_rewriter_agent():
    """
    Creates a LangChain agent that rewrites a conversational user query
    into a search engine-friendly query.
    """
    llm = get_llm_client()

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert at rewriting conversational user queries into concise, effective search engine queries."),
        ("user", "Rewrite the following user query for a search engine:\n\n{query}")
    ])

    return prompt | llm | StrOutputParser()
