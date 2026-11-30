import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

import obsws_python as obs

try:
    client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)
    print("Connected to OBS successfully!")
except Exception as e:
    print("Connection failed:", e)