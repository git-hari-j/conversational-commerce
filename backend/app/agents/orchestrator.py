from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from app.agents.query_rewriter import get_query_rewriter_agent
from app.agents.web_search import search_web
from app.agents.scraper import scrape_and_extract_products
from app.agents.ranking import rank_products
from app.models.schemas import Product
from app.services.file_storage import save_products_to_json

class GraphState(TypedDict):
    original_query: str
    rewritten_query: str
    urls: List[str]
    products: List[Product]
    ranked_products: List[Product]

async def rewrite_query(state: GraphState):
    rewriter = get_query_rewriter_agent()
    rewritten_query = await rewriter.ainvoke({"query": state["original_query"]})
    return {"rewritten_query": rewritten_query}

async def search(state: GraphState):
    urls = await search_web(state["rewritten_query"])
    return {"urls": urls}

async def scrape_and_extract(state: GraphState):
    products = await scrape_and_extract_products(state["urls"])
    return {"products": products}

async def rank(state: GraphState):
    ranked_products = await rank_products(state["original_query"], state["products"])
    save_products_to_json(ranked_products)
    return {"ranked_products": ranked_products}

def create_graph():
    workflow = StateGraph(GraphState)

    workflow.add_node("rewrite_query", rewrite_query)
    workflow.add_node("search", search)
    workflow.add_node("scrape_and_extract", scrape_and_extract)
    workflow.add_node("rank", rank)

    workflow.set_entry_point("rewrite_query")
    workflow.add_edge("rewrite_query", "search")
    workflow.add_edge("search", "scrape_and_extract")
    workflow.add_edge("scrape_and_extract", "rank")
    workflow.add_edge("rank", END)

    return workflow.compile()
