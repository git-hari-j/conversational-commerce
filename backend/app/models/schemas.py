from pydantic import BaseModel, HttpUrl
from typing import Optional

class Product(BaseModel):
    title: str
    price: str
    image: Optional[HttpUrl] = None
    source_url: HttpUrl
    add_to_cart_url: Optional[HttpUrl] = None
