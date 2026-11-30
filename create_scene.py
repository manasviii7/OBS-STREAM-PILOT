import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

import obsws_python as obs

# Take scene name from user
scene_name = input("Enter the name of the new scene: ").strip()

# Create scene
client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)
client.create_scene(scene_name)
print(f"✅ Scene '{scene_name}' created successfully")



