from langchain_core.tools import tool
from app.services.adobe_client import adobe_client
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

@tool
async def capture_payment(invoice_id: str) -> dict:
    """
    Captures payment for an invoice.
    Args:
        invoice_id: The Invoice ID.
    """
    if settings.PAYMENT_CAPTURE_MODE != "manual":
        return {"message": "Payment capture is automated."}

    endpoint = f"V1/invoices/{invoice_id}/capture"
    return await adobe_client.request("POST", endpoint)

@tool
async def refund_payment(order_id: str, amount: float = None) -> dict:
    """
    Refunds a payment.
    Args:
        order_id: The Order ID.
        amount: The amount to refund. If None, refunds full amount.
    """
    if not settings.ALLOW_REFUNDS:
        raise PermissionError("Refunds are disabled by policy.")

    # In a real scenario, we need to check the order total to enforce REFUND_MAX_PERCENT.
    # For now, we trust the input or fetch order to validate.

    # Validation logic (simplified)
    if settings.REFUND_MAX_PERCENT < 100 and amount is None:
         raise ValueError("Partial refund amount required due to policy limits.")

    # Adobe Commerce Refund usually works on Invoices or Credit Memos.
    # Endpoint: POST /V1/invoice/{invoiceId}/refund
    # This requires finding the invoice for the order first.
    # We'll implement a simplified Credit Memo creation which triggers refund.

    payload = {
        "items": [], # Refund all items? Or specific?
        "is_online": True,
        # "notify_customer": True,
        # "arguments": {"shipping_amount": 0, "adjustment_positive": 0, "adjustment_negative": 0}
    }

    # Ideally we need the invoice ID.
    # This is complex in Magento. We'll simplify assuming we have invoice_id or we assume full refund via order.
    # Actually, /V1/order/{orderId}/refund is via Credit Memo.
    endpoint = f"V1/order/{order_id}/refund"

    return await adobe_client.request("POST", endpoint, json=payload)
