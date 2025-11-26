from typing import List, Dict
from app.models.schemas import Product

class CartManager:
    """
    A simple in-memory cart manager.

    NOTE: This is a singleton and will be shared across all users.
    It is not suitable for a production environment with multiple users.
    For a production application, this should be replaced with a more robust
    solution that handles user sessions and persists data (e.g., using a
    database or a session-based cache).
    """
    def __init__(self):
        self.cart: Dict[str, Product] = {}

    def add_to_cart(self, product: Product):
        self.cart[product.source_url] = product

    def get_cart(self) -> List[Product]:
        return list(self.cart.values())

cart_manager = CartManager()
