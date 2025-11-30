import json
from typing import List
from app.models.schemas import Product
import os
import time

DATA_DIR = "scraped_data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

def save_products_to_json(products: List[Product]):
    """
    Saves a list of products to a JSON file with a unique filename.
    """
    timestamp = int(time.time())
    filename = f"products_{timestamp}.json"
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, "w") as f:
        json.dump([product.model_dump() for product in products], f, indent=4)
