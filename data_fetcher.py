import json
import os
from pathlib import Path

def fetch_data(live=False):
    if not live:
        return json.loads((Path(__file__).parent / "examples/mock_data.json").read_text(encoding="utf-8"))
    import requests
    url = os.environ["OTA_API_URL"]
    if not url.startswith("https://"):
        raise ValueError("HTTPS required")
    response = requests.get(url, headers={"Authorization": "Bearer " + os.environ["OTA_API_TOKEN"]}, timeout=15)
    response.raise_for_status()
    return response.json()
