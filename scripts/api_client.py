import requests
from app.main import track

TRACK_API = f"http://127.0.0.1:8000/track"


def send_tracking_event(event: dict):
    """
    Send one interaction event to FastAPI.
    """

    try:
        response = requests.post(
            TRACK_API,
            json=event,
            timeout=5
        )

        if response.status_code == 200:
            print(f"✓ Sent: {event}")
        else:
            print(f"✗ Failed ({response.status_code})")
            print(response.text)

    except Exception as e:
        print("API Error:", e)