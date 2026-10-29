
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

DB_PATH = "/data/sportshop.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    with open("/app/init.sql", "r", encoding="utf-8") as file:
        conn.executescript(file.read())
    conn.close()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/products":
            conn = sqlite3.connect(DB_PATH)
            rows = conn.execute(
                "SELECT id, name, price, description FROM products"
            ).fetchall()
            conn.close()

            products = [
                {
                    "id": row[0],
                    "name": row[1],
                    "price": row[2],
                    "description": row[3]
                }
                for row in rows
            ]

            data = json.dumps(
                products, ensure_ascii=False
            ).encode("utf-8")

            self.send_response(200)
            self.send_header(
                "Content-Type", "application/json; charset=utf-8"
            )
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self.send_response(404)
            self.end_headers()

init_db()
HTTPServer(("0.0.0.0", 5001), Handler).serve_forever()
