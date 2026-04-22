import obsws_python as obs

client = obs.ReqClient(host="localhost", port=4455, password="manasvi@123")

scene_name = "phase"
client.remove_scene(scene_name)

print(f"🗑️ Scene deleted: {scene_name}")