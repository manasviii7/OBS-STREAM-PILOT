import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

import obsws_python as obs

client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)

media_source = "Video Capture Device"  # OBS media source name
client.trigger_media_input_action(media_source, "OBS_WEBSOCKET_MEDIA_INPUT_ACTION_PLAY")

print(f"▶️ Playing media: {media_source}")
