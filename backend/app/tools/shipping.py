from langchain_core.tools import tool
from app.services.adobe_client import adobe_client
from app.core.config import settings

@tool
async def track_shipment(order_id: str) -> dict:
    """
    Get shipment tracking info for an order.
    Args:
        order_id: The Order ID.
    """
    if not settings.ENABLE_FULFILLMENT_AGENT:
        return {"error": "Fulfillment tracking is disabled."}

    # Endpoint: /V1/orders/{orderId}/shipments
    endpoint = f"V1/orders/{order_id}/shipments"
    shipments = await adobe_client.request("GET", endpoint)

    # Check if shipments exist and have tracks
    if not shipments.get("items"):
        return {"message": "No shipments found for this order."}

    return shipments
