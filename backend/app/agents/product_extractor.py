from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from app.core.llm_client import get_llm_client
from app.models.schemas import Product
from app.services.product_extractor import extract_product_data_from_html
from typing import Optional, Dict

async def extract_product_with_llm(html: str) -> Optional[Dict]:
    """
    Uses an LLM to extract product data from a raw HTML page.
    """
    llm = get_llm_client()

    parser = JsonOutputParser(pydantic_object=Product)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert at extracting product information from raw HTML. You should return the extracted data in a JSON format."),
        ("user", "Extract the product data from the following HTML:\n\n{html}\n\n{format_instructions}")
    ])

    chain = prompt | llm | parser

    return await chain.ainvoke({"html": html, "format_instructions": parser.get_format_instructions()})


async def extract_product(url: str, html: str) -> Optional[Product]:
    """
    Orchestrates the product extraction process.
    First, it tries to extract data using CSS selectors.
    If that fails, it falls back to the LLM-based extractor.
    """

    # Try with selectors first
    product = extract_product_data_from_html(url, html)

    if product:
        return product

    # If selectors fail, try with an LLM
    product_dict = await extract_product_with_llm(html)

    if product_dict:
        return Product(**product_dict)

    return None
