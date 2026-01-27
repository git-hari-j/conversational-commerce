from langchain_core.tools import tool
from app.services.adobe_client import adobe_client
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

async def _verify_stock(sku: str, qty: int):
    """Internal helper to verify stock."""
    # We reproduce the logic of check_stock tool here to avoid circular imports or overhead
    endpoint = f"V1/stockItems/{sku}"
    try:
        stock_data = await adobe_client.request("GET", endpoint)
        is_in_stock = stock_data.get("is_in_stock", False)
        qty_available = stock_data.get("qty", 0)

        if not is_in_stock:
            raise ValueError(f"Product {sku} is out of stock.")
        if qty_available < qty:
            raise ValueError(f"Insufficient stock for {sku}. Requested: {qty}, Available: {qty_available}")

    except Exception as e:
        # If stock check fails (e.g. API error), we default to blocking if strict, or logging if loose.
        # Strict enforcement:
        logger.error(f"Stock check error: {e}")
        raise ValueError(f"Could not verify stock for {sku}: {str(e)}")

@tool
async def create_empty_cart() -> str:
    """Creates an empty cart and returns the cart ID."""
    # POST /V1/guest-carts
    try:
        return await adobe_client.request("POST", "V1/guest-carts")
    except Exception as e:
        return f"Error creating cart: {e}"

@tool
async def get_cart(cart_id: str) -> dict:
    """
    Get cart details.
    Args:
        cart_id: The cart ID (hash) or 'mine'.
    """
    if cart_id == "mine":
        endpoint = "V1/carts/mine"
    else:
        endpoint = f"V1/guest-carts/{cart_id}"
    try:
        return await adobe_client.request("GET", endpoint)
    except Exception as e:
        return {"error": f"Failed to get cart: {e}"}

@tool
async def add_to_cart(cart_id: str, sku: str, qty: int) -> dict:
    """
    Add item to cart.
    Args:
        cart_id: The cart ID.
        sku: Product SKU.
        qty: Quantity to add.
    """
    try:
        if settings.REQUIRE_STOCK_CHECK:
            await _verify_stock(sku, qty)

        # Payload structure for Magento
        payload = {
            "cartItem": {
                "sku": sku,
                "qty": qty,
                "quote_id": cart_id # Sometimes required/ignored depending on endpoint
            }
        }

        if cart_id == "mine":
            endpoint = "V1/carts/mine/items"
        else:
            endpoint = f"V1/guest-carts/{cart_id}/items"

        return await adobe_client.request("POST", endpoint, json=payload)
    except ValueError as e:
        return {"error": str(e)}
    except Exception as e:
        return {"error": f"Failed to add to cart: {e}"}

@tool
async def update_cart_item(cart_id: str, item_id: int, qty: int) -> dict:
    """
    Update item quantity in cart.
    Args:
        cart_id: The cart ID.
        item_id: The Item ID (not SKU).
        qty: New quantity.
    """
    try:
        payload = {
            "cartItem": {
                "item_id": item_id,
                "qty": qty,
                "quote_id": cart_id
            }
        }

        if cart_id == "mine":
            endpoint = f"V1/carts/mine/items/{item_id}"
        else:
            endpoint = f"V1/guest-carts/{cart_id}/items/{item_id}"

        return await adobe_client.request("PUT", endpoint, json=payload)
    except Exception as e:
        return {"error": str(e)}

@tool
async def remove_cart_item(cart_id: str, item_id: int) -> bool:
    """
    Remove item from cart.
    Args:
        cart_id: The cart ID.
        item_id: The Item ID.
    """
    try:
        if cart_id == "mine":
            endpoint = f"V1/carts/mine/items/{item_id}"
        else:
            endpoint = f"V1/guest-carts/{cart_id}/items/{item_id}"

        await adobe_client.request("DELETE", endpoint)
        return True
    except Exception as e:
        return False
