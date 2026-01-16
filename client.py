import requests
import uuid
import time

server_url = "http://localhost:5000/order"


# Generate Idem Key
idem_key = str(uuid.uuid4())


headers = {
    "Idempotency-Key": idem_key
}

# Send the same request twice
for i in range(2):
    print(f"\nRequest {i+1}")
    response = requests.post(server_url, headers=headers, )
    print(response.json())
    time.sleep(0.5)
    