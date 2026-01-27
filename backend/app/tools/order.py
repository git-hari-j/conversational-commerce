from langchain_core.tools import tool
from app.services.adobe_client import adobe_client
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

@tool
async def get_order_status(order_id: str) -> dict:
    """
    Get the status and details of a specific order.
    Args:
        order_id: The Order Increment ID.
    """
    # Uses search criteria to find by increment_id, or direct load if ID is entity_id.
    # Usually users know Increment ID (e.g. 000000001).
    endpoint = "V1/orders"
    params = {
        "searchCriteria[filter_groups][0][filters][0][field]": "increment_id",
        "searchCriteria[filter_groups][0][filters][0][value]": order_id,
        "searchCriteria[filter_groups][0][filters][0][condition_type]": "eq"
    }
    result = await adobe_client.request("GET", endpoint, params=params)
    items = result.get("items", [])
    if not items:
        return {"error": "Order not found"}
    return items[0]

@tool
async def get_my_orders(email: str = None) -> dict:
    """
    Get order history.
    Args:
        email: Filter by email if provided (admin/integration mode).
    """
    # Assuming 'mine' context or search by email
    if email:
        endpoint = "V1/orders"
        params = {
            "searchCriteria[filter_groups][0][filters][0][field]": "customer_email",
            "searchCriteria[filter_groups][0][filters][0][value]": email,
            "searchCriteria[filter_groups][0][filters][0][condition_type]": "eq",
            "searchCriteria[pageSize]": 5,
            "searchCriteria[sortOrders][0][field]": "created_at",
            "searchCriteria[sortOrders][0][direction]": "DESC"
        }
        return await adobe_client.request("GET", endpoint, params=params)
    else:
        # If using a customer token, could use /V1/orders/mine?
        # But Magento 2 doesn't have a direct /V1/orders/mine usually, it uses searchCriteria with filtered customer_id implied?
        # Actually /V1/orders has strict permissions.
        # We will assume this tool is used by an agent that has identified the user's email or ID.
        return {"error": "Email is required to fetch orders."}

@tool
async def cancel_order(order_id: str) -> dict:
    """
    Cancels an order.
    Args:
        order_id: The Order ID (entity_id).
    """
    if not settings.ALLOW_ORDER_CANCEL:
        raise PermissionError("Order cancellation is disabled by policy.")

    # Endpoint: POST /V1/orders/{id}/cancel
    # Note: Requires entity_id, not increment_id.
    # If we only have increment_id, we might need to lookup first.
    # For simplicity, we assume the agent handles the ID resolution or we accept entity_id.

    endpoint = f"V1/orders/{order_id}/cancel"
    return await adobe_client.request("POST", endpoint)
