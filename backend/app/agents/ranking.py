from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from app.core.llm_client import get_llm_client
from app.models.schemas import Product
from typing import List, Dict

async def rank_products(query: str, products: List[Product]) -> List[Product]:
    """
    Ranks a list of products based on a user's query.
    """
    llm = get_llm_client()

    parser = JsonOutputParser()

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert at ranking products based on a user's query. You should return a ranked list of the products as a JSON list of dictionaries."),
        ("user", "Rank the following products based on the user's query: '{query}'\n\nProducts:\n{products}\n\n{format_instructions}")
    ])

    chain = prompt | llm | parser

    product_dicts = [p.dict() for p in products]

    ranked_products_json = await chain.ainvoke({"query": query, "products": product_dicts, "format_instructions": parser.get_format_instructions()})

    ranked_products = [Product(**p) for p in ranked_products_json]

    return ranked_products
