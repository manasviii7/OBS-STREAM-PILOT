import os
from dotenv import load_dotenv
load_dotenv()
OBS_PASSWORD = os.getenv("OBS_PASSWORD", "your_obs_websocket_password")

import obsws_python as obs

client = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD)

transition_name = "Fade"   # or "Cut", "Swipe", "Slide"
duration = 500  # ms

client.set_current_scene_transition(transition_name)
client.set_current_scene_transition_duration(duration)

print(f"🔄 Transition set: {transition_name} ({duration} ms)")