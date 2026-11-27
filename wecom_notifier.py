import os
from urllib.parse import urlsplit

def notify(message, send=False):
    if not send:
        print(message)
        return
    import requests
    url = os.environ["WECHAT_WEBHOOK_URL"]
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.netloc != "qyapi.weixin.qq.com" or parsed.path != "/cgi-bin/webhook/send":
        raise ValueError("Invalid WeCom webhook endpoint")
    try:
        response = requests.post(url, json={"msgtype": "text", "text": {"content": message}}, timeout=15)
        response.raise_for_status()
        if response.json().get("errcode") != 0:
            raise RuntimeError("WeCom rejected notification")
    except requests.RequestException:
        raise RuntimeError("Notification request failed") from None
