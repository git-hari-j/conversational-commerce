# Agentic Commerce Platform Design

## 1. System Architecture

The system is a multi-agent architecture built on **LangGraph**. It utilizes a **Hub-and-Spoke** topology where a central **Orchestrator Agent** routes user intents to specialized domain agents.

### Tech Stack
- **Framework:** LangGraph (State Management & Orchestration)
- **LLM:** Azure OpenAI (GPT-5 / GPT-4 Turbo)
- **State Store:** Redis
- **Integration:** Adobe Commerce 2.4.8 REST APIs
- **Observability:** OpenTelemetry

## 2. Agent Table

| Agent Name | Domain | Responsibility | Tools | Env Vars |
| :--- | :--- | :--- | :--- | :--- |
| **Orchestrator** | Routing | Analyzes user input and routes to the correct domain agent. Does NOT modify state. | None | `LLM_MODEL` |
| **ProductAgent** | Discovery | Search, filter, and recommend products. | `search_products`, `get_product_details` | `ADOBE_BASE_URL` |
| **CartAgent** | Cart | Manage cart items. Enforces stock checks. | `get_cart`, `add_to_cart`, `update_item`, `remove_item`, `check_stock` | `REQUIRE_STOCK_CHECK` |
| **PricingInventoryAgent**| Validation | Check price and stock availability (read-only). | `check_stock`, `get_product_price` | `ADOBE_BASE_URL` |
| **CheckoutAgent** | Checkout | Validates cart and prepares for order placement. | `set_shipping_address`, `set_billing_address`, `get_shipping_methods`, `set_shipping_method` | `REQUIRE_ADDRESS_VALIDATION` |
| **OrderAgent** | Orders | Order history and status tracking. | `get_order_status`, `get_order_history`, `cancel_order` | `ALLOW_ORDER_CANCEL` |
| **PaymentAgent** | Payments | Handle refunds and payment capture. | `capture_payment`, `refund_payment` | `ALLOW_REFUNDS`, `REFUND_MAX_PERCENT` |
| **FulfillmentAgent** | Fulfillment| Track shipments. | `track_shipment` | `ENABLE_FULFILLMENT_AGENT` |

## 3. Tool Definitions

All tools wrap Adobe Commerce REST APIs.

### Cart Tools

```python
def add_to_cart(cart_id: str, sku: str, qty: int) -> dict:
    """
    Adds an item to the cart.
    Endpoint: POST /V1/carts/{cartId}/items
    """
    # Logic:
    # 1. If REQUIRE_STOCK_CHECK, call check_stock(sku)
    # 2. If valid, call POST /items
```

### Product Tools

```python
def check_stock(sku: str) -> dict:
    """
    Checks if a product is in stock.
    Endpoint: GET /V1/stockItems/{sku}
    """
```

### Order Tools

```python
def get_order_status(order_id: str) -> str:
    """
    Gets the current status of an order.
    Endpoint: GET /V1/orders/{order_id}
    """
```

### Payment Tools

```python
def refund_payment(order_id: str, amount: float = None) -> dict:
    """
    Refunds an order.
    Endpoint: POST /V1/invoice/{invoiceId}/refund
    """
    # Logic:
    # 1. Check ALLOW_REFUNDS
    # 2. Check REFUND_MAX_PERCENT
```

## 4. Orchestrator Routing Logic

The Orchestrator uses an LLM to classify the user's intent into one of the following categories:
- `PRODUCT_DISCOVERY` -> ProductAgent
- `CART_MANAGE` -> CartAgent
- `CHECKOUT` -> CheckoutAgent
- `ORDER_QUERY` -> OrderAgent
- `PAYMENT_OP` -> PaymentAgent
- `FULFILLMENT` -> FulfillmentAgent
- `GENERAL` -> Direct Response

```python
# Pseudocode
class Intent(BaseModel):
    category: Literal["PRODUCT_DISCOVERY", "CART_MANAGE", ...]

intent = llm.with_structured_output(Intent).invoke(messages)

if intent.category == "CART_MANAGE":
    return "cart_node"
elif intent.category == "ORDER_QUERY":
    return "order_node"
# ...
```

## 5. Guardrails

Global and Agent-specific guardrails are enforced via Environment Variables.

- **`REQUIRE_STOCK_CHECK`**: `CartAgent` MUST verify stock before calling `add_to_cart`.
- **`ALLOW_ORDER_CANCEL`**: `OrderAgent` checks this before calling `cancel_order`.
- **`ALLOW_REFUNDS`**: `PaymentAgent` checks this before processing refunds.

## 6. State Management

- **Graph State**:
  ```python
  class AgentState(TypedDict):
      messages: Annotated[list[AnyMessage], operator.add]
      cart_id: Optional[str]
      context: dict
  ```
- **Persistence**: Redis is used to persist the state between turns using `session_id`.
