import json
import os
import socket
import uuid
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MENU_FILE = os.path.join(BASE_DIR, "menu_data.json")
CREDS_FILE = os.path.join(BASE_DIR, "admin_credentials.json")
ORDERS_FILE = os.path.join(BASE_DIR, "orders.json")


def load_json(path, default):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def find_available_port(start_port=8080, max_tries=50):
    for port in range(start_port, start_port + max_tries):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    raise RuntimeError("No available port found")


class FoodAppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def _send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        if length == 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/menu":
            items = load_json(MENU_FILE, [])
            available_items = [item for item in items if item.get("available", True)][:5]
            return self._send_json(200, {"items": available_items})

        if parsed.path == "/api/admin/menu":
            items = load_json(MENU_FILE, [])
            return self._send_json(200, {"items": items})

        if parsed.path == "/":
            self.path = "/index.html"
        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        data = self._read_json()

        if parsed.path == "/api/admin/login":
            creds = load_json(CREDS_FILE, {})
            if (
                data.get("username") == creds.get("username")
                and data.get("password") == creds.get("password")
            ):
                return self._send_json(200, {"ok": True})
            return self._send_json(401, {"ok": False, "error": "Invalid credentials"})

        if parsed.path == "/api/admin/menu":
            items = load_json(MENU_FILE, [])
            next_id = max((item.get("id", 0) for item in items), default=0) + 1
            new_item = {
                "id": next_id,
                "name": str(data.get("name", "")).strip(),
                "price": float(data.get("price", 0)),
                "description": str(data.get("description", "")).strip(),
                "available": bool(data.get("available", True)),
            }
            if not new_item["name"] or new_item["price"] <= 0:
                return self._send_json(400, {"error": "Valid name and price required"})
            items.append(new_item)
            save_json(MENU_FILE, items)
            return self._send_json(201, {"item": new_item})

        if parsed.path == "/api/orders":
            cart = data.get("items", [])
            method = data.get("paymentMethod", "UPI")
            if not cart:
                return self._send_json(400, {"error": "Cart is empty"})
            total = sum(float(i.get("price", 0)) * int(i.get("qty", 1)) for i in cart)
            order = {
                "orderId": f"ORD-{uuid.uuid4().hex[:6].upper()}",
                "items": cart,
                "total": total,
                "paymentMethod": method,
                "status": "CONFIRMED",
            }
            orders = load_json(ORDERS_FILE, [])
            orders.append(order)
            save_json(ORDERS_FILE, orders)
            return self._send_json(201, {"order": order})

        return self._send_json(404, {"error": "Not found"})

    def do_PUT(self):
        parsed = urlparse(self.path)
        if parsed.path.startswith("/api/admin/menu/"):
            item_id = int(parsed.path.rsplit("/", 1)[-1])
            data = self._read_json()
            items = load_json(MENU_FILE, [])
            for item in items:
                if item.get("id") == item_id:
                    if "name" in data:
                        item["name"] = str(data["name"]).strip()
                    if "price" in data:
                        item["price"] = float(data["price"])
                    if "description" in data:
                        item["description"] = str(data["description"]).strip()
                    if "available" in data:
                        item["available"] = bool(data["available"])
                    save_json(MENU_FILE, items)
                    return self._send_json(200, {"item": item})
            return self._send_json(404, {"error": "Item not found"})
        return self._send_json(404, {"error": "Not found"})

    def do_DELETE(self):
        parsed = urlparse(self.path)
        if parsed.path.startswith("/api/admin/menu/"):
            item_id = int(parsed.path.rsplit("/", 1)[-1])
            items = load_json(MENU_FILE, [])
            new_items = [i for i in items if i.get("id") != item_id]
            if len(new_items) == len(items):
                return self._send_json(404, {"error": "Item not found"})
            save_json(MENU_FILE, new_items)
            return self._send_json(200, {"ok": True})
        return self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", find_available_port(8080)))
    server = ThreadingHTTPServer(("0.0.0.0", port), FoodAppHandler)
    print(f"Food Order App running at http://localhost:{port}", flush=True)
    server.serve_forever()
