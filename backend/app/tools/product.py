from langchain_core.tools import tool
from app.services.adobe_client import adobe_client
import logging

logger = logging.getLogger(__name__)

@tool
async def search_products(query: str, page: int = 1, page_size: int = 10) -> dict:
    """
    Search for products in the catalog.
    Args:
        query: The search term (e.g., "laptop").
        page: Page number for pagination.
        page_size: Number of results per page.
    """
    # Using simple search criteria for Magento/Adobe Commerce
    endpoint = "V1/products"
    params = {
        "searchCriteria[filter_groups][0][filters][0][field]": "name",
        "searchCriteria[filter_groups][0][filters][0][value]": f"%{query}%",
        "searchCriteria[filter_groups][0][filters][0][condition_type]": "like",
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": page
    }
    return await adobe_client.request("GET", endpoint, params=params)

@tool
async def check_stock(sku: str) -> dict:
    """
    Checks if a product is in stock and returns the quantity.
    Args:
        sku: The product SKU.
    """
    # Endpoint: /V1/stockItems/{productSku}
    # Note: 'stockItems' path might vary based on setup, but this is standard.
    endpoint = f"V1/stockItems/{sku}"
    try:
        return await adobe_client.request("GET", endpoint)
    except Exception as e:
        logger.error(f"Failed to check stock for {sku}: {e}")
        return {"error": "Stock check failed", "details": str(e)}

@tool
async def get_product_details(sku: str) -> dict:
    """
    Get detailed information about a product by SKU.
    Args:
        sku: The product SKU.
    """
    endpoint = f"V1/products/{sku}"
    try:
        return await adobe_client.request("GET", endpoint)
    except Exception:
        return {"error": "Product not found"}
