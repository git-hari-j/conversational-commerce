from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode, tools_condition
from app.agents.state import AgentState
from app.agents.orchestrator import orchestrator_node
from app.agents.product_agent import product_agent_node
from app.agents.cart_agent import cart_agent_node
from app.agents.checkout_agent import checkout_agent_node
from app.agents.order_agent import order_agent_node
from app.agents.payment_agent import payment_agent_node
from app.agents.fulfillment_agent import fulfillment_agent_node
from app.agents.general_agent import general_agent_node

# Import tools for ToolNodes
from app.tools.product import search_products, check_stock, get_product_details
from app.tools.cart import add_to_cart, get_cart, update_cart_item, remove_cart_item, create_empty_cart
from app.tools.checkout import set_shipping_address, get_shipping_methods
from app.tools.order import get_order_status, get_my_orders, cancel_order
from app.tools.payment import capture_payment, refund_payment
from app.tools.shipping import track_shipment

from app.core.config import settings
import redis
from langgraph.checkpoint.memory import MemorySaver

# Tool Nodes
product_tools = [search_products, check_stock, get_product_details]
cart_tools = [add_to_cart, get_cart, update_cart_item, remove_cart_item, create_empty_cart]
checkout_tools = [set_shipping_address, get_shipping_methods]
order_tools = [get_order_status, get_my_orders, cancel_order]
payment_tools = [capture_payment, refund_payment]
fulfillment_tools = [track_shipment]

def build_graph():
    builder = StateGraph(AgentState)

    # Add Nodes
    builder.add_node("orchestrator", orchestrator_node)

    builder.add_node("product_agent", product_agent_node)
    builder.add_node("product_tools", ToolNode(product_tools))

    builder.add_node("cart_agent", cart_agent_node)
    builder.add_node("cart_tools", ToolNode(cart_tools))

    builder.add_node("checkout_agent", checkout_agent_node)
    builder.add_node("checkout_tools", ToolNode(checkout_tools))

    builder.add_node("order_agent", order_agent_node)
    builder.add_node("order_tools", ToolNode(order_tools))

    builder.add_node("payment_agent", payment_agent_node)
    builder.add_node("payment_tools", ToolNode(payment_tools))

    builder.add_node("fulfillment_agent", fulfillment_agent_node)
    builder.add_node("fulfillment_tools", ToolNode(fulfillment_tools))

    builder.add_node("general_responder", general_agent_node)

    # Set Entry Point
    builder.set_entry_point("orchestrator")

    # Orchestrator Routing
    def route_from_orchestrator(state: AgentState):
        return state.get("next_agent", "general_responder")

    builder.add_conditional_edges(
        "orchestrator",
        route_from_orchestrator,
        {
            "product_agent": "product_agent",
            "cart_agent": "cart_agent",
            "checkout_agent": "checkout_agent",
            "order_agent": "order_agent",
            "payment_agent": "payment_agent",
            "fulfillment_agent": "fulfillment_agent",
            "general_responder": "general_responder"
        }
    )

    # Agent -> Tool Edges (Cycle)
    # Product
    builder.add_conditional_edges("product_agent", tools_condition, {"tools": "product_tools", "__end__": END})
    builder.add_edge("product_tools", "product_agent")

    # Cart
    builder.add_conditional_edges("cart_agent", tools_condition, {"tools": "cart_tools", "__end__": END})
    builder.add_edge("cart_tools", "cart_agent")

    # Checkout
    builder.add_conditional_edges("checkout_agent", tools_condition, {"tools": "checkout_tools", "__end__": END})
    builder.add_edge("checkout_tools", "checkout_agent")

    # Order
    builder.add_conditional_edges("order_agent", tools_condition, {"tools": "order_tools", "__end__": END})
    builder.add_edge("order_tools", "order_agent")

    # Payment
    builder.add_conditional_edges("payment_agent", tools_condition, {"tools": "payment_tools", "__end__": END})
    builder.add_edge("payment_tools", "payment_agent")

    # Fulfillment
    builder.add_conditional_edges("fulfillment_agent", tools_condition, {"tools": "fulfillment_tools", "__end__": END})
    builder.add_edge("fulfillment_tools", "fulfillment_agent")

    # General
    builder.add_edge("general_responder", END)

    # Checkpointer
    if settings.LANGGRAPH_STATE_STORE == "redis":
        try:
             from langgraph.checkpoint.redis import RedisSaver
             conn = redis.from_url(settings.REDIS_URL)
             checkpointer = RedisSaver(conn)
        except (ImportError, redis.exceptions.ConnectionError):
            # Fallback
            checkpointer = MemorySaver()
    else:
        checkpointer = MemorySaver()

    return builder.compile(checkpointer=checkpointer)

graph = build_graph()
