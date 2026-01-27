from langchain_core.tools import tool
from app.services.adobe_client import adobe_client

@tool
async def set_shipping_address(cart_id: str, address: dict) -> dict:
    """
    Sets the shipping address for the cart.
    Args:
        cart_id: The Cart ID.
        address: Dictionary containing address fields (firstname, lastname, street, city, etc.)
    """
    payload = {"addressInformation": {"shipping_address": address}}
    if cart_id == "mine":
        endpoint = "V1/carts/mine/shipping-information"
    else:
        endpoint = f"V1/guest-carts/{cart_id}/shipping-information"

    return await adobe_client.request("POST", endpoint, json=payload)

@tool
async def get_shipping_methods(cart_id: str, address: dict) -> list:
    """
    Estimate shipping methods based on address.
    """
    payload = {"address": address}
    if cart_id == "mine":
        endpoint = "V1/carts/mine/estimate-shipping-methods"
    else:
        endpoint = f"V1/guest-carts/{cart_id}/estimate-shipping-methods"

    return await adobe_client.request("POST", endpoint, json=payload)
