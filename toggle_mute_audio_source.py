import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

import obsws_python as obs

client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)

source_name = "Mic/Aux"   # change to your actual audio source
client.toggle_input_mute(source_name)

print(f"🔇 Toggled mute for {source_name}")