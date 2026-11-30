import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

# obs_connect.py
import obsws_python as obs

def connect():
    try:
        client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)
        print("✅ Connected to OBS successfully!")
        return client
    except Exception as e:
        print("❌ Connection failed:", e)
        return None
