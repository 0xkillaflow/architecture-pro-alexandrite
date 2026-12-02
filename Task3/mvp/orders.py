import os

import requests
from flask import Flask
from opentelemetry import trace
from opentelemetry.instrumentation.requests import RequestsInstrumentor

from telemetry import configure_tracing


app = Flask(__name__)
configure_tracing(app, "service-a")
RequestsInstrumentor().instrument()


@app.get("/orders/<int:order_id>")
def get_order(order_id):
    pricing_url = os.environ.get("PRICING_URL", "http://service-b:8080")
    try:
        response = requests.get(f"{pricing_url}/prices/{order_id}", timeout=3)
        response.raise_for_status()
        price = response.json()
    except requests.RequestException:
        return {"error": "Pricing service unavailable"}, 502

    span_context = trace.get_current_span().get_span_context()
    return {"order_id": order_id, "price": price, "trace_id": f"{span_context.trace_id:032x}"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
