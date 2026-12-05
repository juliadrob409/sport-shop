
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.request import urlopen
from urllib.error import URLError


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/products":
            try:
                with urlopen("http://database:5001/products", timeout=5) as response:
                    data = response.read()

                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            except URLError:
                self.send_error(502, "Database unavailable")
        else:
            self.send_response(404)
            self.end_headers()


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
