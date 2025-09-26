import requests, ulid
from sseclient import SSEClient

def U(): return str(ulid.new())

URL = "http://127.0.0.1:8000/assist"
body = {
    "query": {
        "id": U(),
        "prompt": "What is the best yield farm for USDC?"
    },
    "session": {
        "processor_id": U(),
        "activity_id":  U(),
        "request_id":   U(),
        "interactions": []
    }
}

with requests.post(URL, json=body, headers={"Accept": "text/event-stream"}, stream=True) as r:
    r.raise_for_status()
    client = SSEClient(r)
    for event in client.events():
        print("event:", event.event or "message")
        print("data :", event.data)
        print("-" * 40)
