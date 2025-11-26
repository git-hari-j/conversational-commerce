from pydantic import BaseModel, HttpUrl, Field
from typing import Optional

class Product(BaseModel):
    title: str = Field(..., description="The full name of the product.")
    price: str = Field(..., description="The price of the product, including currency.")
    image: Optional[HttpUrl] = Field(None, description="A URL to an image of the product.")
    source_url: HttpUrl = Field(..., description="The URL of the page where the product was found.")
    add_to_cart_url: Optional[HttpUrl] = Field(None, description="A URL to add the product to the shopping cart.")
