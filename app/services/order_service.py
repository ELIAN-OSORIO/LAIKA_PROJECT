import json
from pathlib import Path
from datetime import datetime


class OrderService:

    def __init__(self):
        self.data_path = Path("app/mock/orders.json")

    # -------------------------
    # Helpers internos
    # -------------------------

    def _load_data(self):
        with open(self.data_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save_data(self, data):
        with open(self.data_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    # -------------------------
    # Dashboard
    # -------------------------

    def get_all_items(self):
        data = self._load_data()
        raw_orders = data.get("data", [])

        items = []

        for order in raw_orders:
            workflow = order.get("workflow", {})

            for item in order.get("order_items", []):
                items.append(
                    {
                        "order_number": order["attributes"]["order_number"],
                        "workflow": workflow,
                        "sku": item.get("sku"),
                        "image": item.get("product_snapshot", {}).get("thumbnail_url"),
                        "size": item.get("size"),
                        "material": item.get("material"),
                        "quantity": item.get("quantity"),
                    }
                )

        return items

    # -------------------------
    # Escaneo Corte
    # -------------------------

    def mark_cutting_completed(self, order_number):
        data = self._load_data()
        updated = False

        for order in data.get("data", []):
            if order["attributes"]["order_number"] == order_number:

                # Si no existe workflow lo creamos
                if "workflow" not in order:
                    order["workflow"] = {
                        "cutting": {"status": "pending", "completed_at": None},
                        "printing": {"status": "pending", "completed_at": None},
                    }

                order["workflow"]["cutting"]["status"] = "completed"
                order["workflow"]["cutting"][
                    "completed_at"
                ] = datetime.utcnow().isoformat()

                updated = True
                break

        if updated:
            self._save_data(data)

        return updated
