import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

import obsws_python as obs

client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)

scenes = client.get_scene_list()
print("🎬 Available scenes:")
for s in scenes.scenes:
    print(" -", s['sceneName'])