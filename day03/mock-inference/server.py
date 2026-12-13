import json
import os
import time
import random

from http.server import(
    BaseHTTPRequestHandler,
    ThreadingHTTPServer,
)

MODE_NAME = os.getenv("MODE_NAME", "mock-llm")
PORT = int(os.getenv("PORT", "8000"))

class Handler(BaseHTTPRequestHandler):
    
    def send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type", "application/json"
        )
        self.send_header(
            "Content-Length", str(len(body))
        )
        self.end_headers()
        self.wfile.write(body)
    
    def do_GET(self):
        if self.path == "/health":
            self.send_json({
                "status": "ok",
                "model": MODE_NAME,
            })

        elif self.path == "/generate":
            start = time.perf_counter()

            tokens = random.randint(16, 128)
            time.sleep(random.uniform(0.1, 0.5))

            elapsed = time.perf_counter() - start

            self.send_json({
                "model": MODE_NAME,
                "tokens": tokens,
                "latency_ms": round(elapsed * 1000, 2),
                "throughput": round(tokens / elapsed, 2),
            })

        else:
            self.send_json(
                {"error": "Not found"},
                status=404,
            )
if __name__ == "__main__":
    server = ThreadingHTTPServer(
        ("0.0.0.0", PORT),
        Handler,
    )

    print(
        f"Serving {MODE_NAME} on port {PORT}",
        flush=True,
    )

    server.serve_forever()