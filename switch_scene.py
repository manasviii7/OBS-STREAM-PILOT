import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

import obsws_python as obs

client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)
client.set_current_program_scene("manasvi")
print("✅ Switched to scene: manasvi")