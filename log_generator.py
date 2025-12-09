import requests
import random
import time
from datetime import datetime
from faker import Faker

# --- Configuration ---
BACKEND_URL = "http://localhost:8000/log"
FAKE = Faker()

# --- Log Generation Parameters ---
URL_PATHS = [
    "/",
    "/products/item/123",
    "/products/category/electronics",
    "/cart",
    "/checkout/payment",
    "/user/profile",
    "/api/v1/data",
    "/about-us",
    "/contact",
    "/static/style.css",
    "/static/main.js"
]

HTTP_METHODS = ["GET", "POST", "PUT", "DELETE"]
HTTP_STATUS_CODES = [200, 201, 301, 404, 401, 500, 503]
# Give more weight to common status codes
STATUS_WEIGHTS = [10, 3, 2, 2, 1, 1, 1] 

def generate_log_entry():
    """Generates a single fake log entry string."""
    ip = FAKE.ipv4()
    # Format: 09/Dec/2025:10:30:00 +0000
    timestamp = datetime.now().strftime('%d/%b/%Y:%H:%M:%S %z')
    method = random.choice(HTTP_METHODS)
    path = random.choice(URL_PATHS)
    protocol = "HTTP/1.1"
    request = f"{method} {path} {protocol}"
    status = random.choices(HTTP_STATUS_CODES, weights=STATUS_WEIGHTS, k=1)[0]
    size = random.randint(50, 5000)

    return f'{ip} - - [{timestamp}] "{request}" {status} {size}'

def send_log_entry():
    """Sends a generated log entry to the backend."""
    log = generate_log_entry()
    try:
        response = requests.post(BACKEND_URL, json={"log": log})
        response.raise_for_status()
        print(f"Sent log: {log}")
    except requests.exceptions.RequestException as e:
        print(f"Error sending log: {e}")

if __name__ == "__main__":
    print("Starting log generator...")
    while True:
        send_log_entry()
        # Simulate realistic, uneven traffic
        time.sleep(random.uniform(0.2, 1.5))
