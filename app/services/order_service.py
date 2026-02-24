import json
from pathlib import Path


class OrderService:

    def __init__(self):
        self.data_path = Path("app/mock/orders.json")

    def get_all_items(self):
        with open(self.data_path) as f:
            raw_data = json.load(f)["data"]

        items = []

        for order in raw_data:
            for item in order.get("order_items", []):
                items.append(
                    {
                        "order_number": order["attributes"]["order_number"],
                        "sku": item.get("sku"),
                        "image": item.get("product_snapshot", {}).get("thumbnail_url"),
                        "size": item.get("size"),
                        "material": item.get("material"),
                        "quantity": item.get("quantity"),
                    }
                )

        return items
