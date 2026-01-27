import pytest
from unittest.mock import AsyncMock, patch
from app.tools.cart import add_to_cart
from app.tools.order import cancel_order
from app.core.config import settings

@pytest.mark.asyncio
async def test_add_to_cart_enforces_stock_check():
    # Mock adobe_client.request
    with patch("app.tools.cart.adobe_client.request", new_callable=AsyncMock) as mock_request:
        # Mock stock check response (out of stock)
        mock_request.side_effect = [
            {"is_in_stock": False, "qty": 0}, # First call: stock check
        ]

        settings.REQUIRE_STOCK_CHECK = True

        # Now it returns a dict with error, does not raise
        result = await add_to_cart.ainvoke({"cart_id": "123", "sku": "test-sku", "qty": 1})

        assert "error" in result
        assert "is out of stock" in result["error"]

        # Verify stock check was called
        args, _ = mock_request.call_args_list[0]
        assert "V1/stockItems/test-sku" in args[1]

@pytest.mark.asyncio
async def test_add_to_cart_success():
    with patch("app.tools.cart.adobe_client.request", new_callable=AsyncMock) as mock_request:
        # 1. Stock check success
        # 2. Add to cart success
        mock_request.side_effect = [
            {"is_in_stock": True, "qty": 10},
            {"item_id": 1, "sku": "test-sku", "qty": 1}
        ]

        settings.REQUIRE_STOCK_CHECK = True

        result = await add_to_cart.ainvoke({"cart_id": "123", "sku": "test-sku", "qty": 1})
        assert result["item_id"] == 1

@pytest.mark.asyncio
async def test_cancel_order_guardrail():
    settings.ALLOW_ORDER_CANCEL = False

    with pytest.raises(PermissionError, match="disabled by policy"):
        await cancel_order.ainvoke({"order_id": "123"})

    settings.ALLOW_ORDER_CANCEL = True
    with patch("app.tools.order.adobe_client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {"success": True}
        await cancel_order.ainvoke({"order_id": "123"})
        mock_request.assert_called_once()
