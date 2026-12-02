from flask import Flask

from telemetry import configure_tracing


app = Flask(__name__)
configure_tracing(app, "service-b")


@app.get("/prices/<int:order_id>")
def get_price(order_id):
    return {"order_id": order_id, "amount": 12500, "currency": "RUB"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
