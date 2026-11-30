import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

import obsws_python as obs

client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)

source_name = "camera"
new_text = "hii"

client.set_input_settings(source_name, {"text": new_text}, overlay=True)

print(f"📝 Updated text source {camera} → {hii}")