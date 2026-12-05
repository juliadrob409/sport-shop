
import unittest
import threading
import urllib.request
from urllib.error import HTTPError, URLError
from unittest.mock import patch

from http.server import HTTPServer
from server import Handler


class TestServer(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(
            target=cls.server.serve_forever,
            daemon=True
        )
        cls.thread.start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    @patch("server.urlopen")
    def test_get_products_success(self, mock_urlopen):
        mock_response = mock_urlopen.return_value.__enter__.return_value
        mock_response.read.return_value = b'[{"id": 1, "name": "Ball"}]'

        with urllib.request.urlopen(self.url + "/products") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(
                response.headers["Content-Type"],
                "application/json; charset=utf-8"
            )
            self.assertEqual(
                response.read(),
                b'[{"id": 1, "name": "Ball"}]'
            )

        mock_urlopen.assert_called_once_with(
            "http://database:5001/products",
            timeout=5
        )

    def test_invalid_path(self):
        with self.assertRaises(HTTPError) as error:
            urllib.request.urlopen(self.url + "/invalid")

        self.assertEqual(error.exception.code, 404)

    @patch("server.urlopen", side_effect=URLError("Connection failed"))
    def test_database_unavailable(self, mock_urlopen):
        with self.assertRaises(HTTPError) as error:
            urllib.request.urlopen(self.url + "/products")

        self.assertEqual(error.exception.code, 502)


if __name__ == "__main__":
    unittest.main()
