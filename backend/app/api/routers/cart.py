from fastapi import APIRouter
from app.models.schemas import Product
from app.services.cart_manager import cart_manager
from typing import List

router = APIRouter()

@router.post("/cart/add")
async def add_to_cart(product: Product):
    cart_manager.add_to_cart(product)
    return {"message": "Product added to cart successfully."}

@router.get("/cart/view", response_model=List[Product])
async def view_cart():
    return cart_manager.get_cart()
