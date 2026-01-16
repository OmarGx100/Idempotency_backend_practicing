# This is a simple flask application to practice the Idempotency backend Concept
# we will just use an in-memory cache layer to store the Idempontenct Key just for learning purpose, but in real world application
# you would typically use redis, or any other in-memory caching tool for better performance and scalability
from flask import Flask, request, jsonify, abort
import uuid


app = Flask(__name__)


# In-memory cache
orders = {}
idempotency_store = {}


@app.route("/order", methods = ["POST"])
def create_order():

    idem_key = request.headers.get("idempotency_key", None)


    if not idem_key:
        abort(400, "Missing `idempotency_key`, please provide it....")
    

    # Making sure that this idem_key is new one so we can process this request
    if idem_key in idempotency_store:
        print("🔁 Duplicate request detected")
        return jsonify(f"duplicate idem_key..., {idempotency_store[idem_key]}")


    order_id = str(uuid.uuid4())
    orders[order_id] = {"status" : "created"}


    response = {
        "order_id" : order_id,
        "status" : "created"
    }

    # Store response for idempotency
    idempotency_store[idem_key] = response

    print("✅ Order created")
    return jsonify(response), 201

if __name__ == "__main__":
    app.run(port=5000, debug=True)