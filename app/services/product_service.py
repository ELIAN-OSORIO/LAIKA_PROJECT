import json
from pathlib import Path
from datetime import datetime
from app.models.product_model import Product, Price, Stock, Category


class ProductService:

    def __init__(self):
        self.data_path = Path("app/mock/products.json")

    def get_all(self):
        with open(self.data_path) as f:
            raw_data = json.load(f)["data"]

        products = []

        for item in raw_data:
            product = Product(
                id=item["id"],
                sku=item["sku"],
                name=item["name"],
                description=item["description"],
                price=Price(**item["price"]),
                category=Category(**item["category"]),
                stock=Stock(**item["stock"]),
                status=item["status"],
                is_featured=item["is_featured"],
                tags=item["tags"],
                created_at=datetime.fromisoformat(item["created_at"].replace("Z", "")),
                updated_at=datetime.fromisoformat(item["updated_at"].replace("Z", "")),
                deleted_at=(
                    datetime.fromisoformat(item["deleted_at"].replace("Z", ""))
                    if item["deleted_at"]
                    else None
                ),
                created_by=item["created_by"],
                updated_by=item["updated_by"],
            )
            products.append(product)

        return products
