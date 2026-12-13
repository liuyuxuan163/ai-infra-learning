import json
import time
import urllib.request

URL = "http://127.0.0.1:8000/generate"

num_requests = 10
total_tokens = 0

start = time.perf_counter()

for i in range(num_requests):
    with urllib.request.urlopen(
        URL, timeout=10
    ) as response:
        data = json.load(response)

    total_tokens += data["tokens"]

    print(
        f"Request {i + 1}: "
        f"{data['latency_ms']} ms"
    )

elapsed = time.perf_counter() - start

print(f"Total requests: {num_requests}")
print(f"Total tokens: {total_tokens}")
print(f"Elapsed: {elapsed:.2f} s")
print(f"Requests/s: {num_requests / elapsed:.2f}")
print(f"Tokens/s: {total_tokens / elapsed:.2f}")