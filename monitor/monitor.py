
import time
from urllib.request import urlopen
from urllib.error import URLError

while True:
    try:
        with urlopen("http://backend:5000/products", timeout=5) as response:
            print(f"Backend доступен. Код: {response.status}", flush=True)
    except URLError as error:
        print(f"Backend недоступен: {error}", flush=True)

    time.sleep(30)
