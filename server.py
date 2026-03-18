from flask import Flask, jsonify, request
import obsws_python as obs

app = Flask(__name__)

# OBS connection settings
HOST = "localhost"
PORT = 4455
PASSWORD = "cocobaby@130306"

# Connect to OBS
client = obs.ReqClient(host=HOST, port=PORT, password=PASSWORD)


# -------------------------
# BASIC ROUTE
# -------------------------
@app.route("/")
def home():
    return jsonify({
        "message": "OBS Stream Pilot API Running"
    })


# -------------------------
# RECORDING CONTROLS
# -------------------------
@app.route("/start_recording", methods=["GET"])
def start_recording():
    client.start_record()
    return jsonify({"status": "Recording Started"})


@app.route("/stop_recording", methods=["GET"])
def stop_recording():
    client.stop_record()
    return jsonify({"status": "Recording Stopped"})


# -------------------------
# STREAMING CONTROLS
# -------------------------
@app.route("/start_stream", methods=["GET"])
def start_stream():
    client.start_stream()
    return jsonify({"status": "Streaming Started"})


@app.route("/stop_stream", methods=["GET"])
def stop_stream():
    client.stop_stream()
    return jsonify({"status": "Streaming Stopped"})


# -------------------------
# SCENE CONTROLS
# -------------------------
@app.route("/create_scene", methods=["POST"])
def create_scene():

    data = request.get_json()
    scene_name = data.get("scene")

    client.create_scene(scene_name)

    return jsonify({
        "status": "Scene Created",
        "scene": scene_name
    })


@app.route("/switch_scene", methods=["POST"])
def switch_scene():

    data = request.get_json()
    scene_name = data.get("scene")

    client.set_current_program_scene(scene_name)

    return jsonify({
        "status": "Scene Switched",
        "scene": scene_name
    })


# -------------------------
# LIST SCENES
# -------------------------
@app.route("/list_scenes", methods=["GET"])
def list_scenes():

    scenes = client.get_scene_list()

    scene_names = []
    for scene in scenes.scenes:
        scene_names.append(scene["sceneName"])

    return jsonify({
        "scenes": scene_names
    })


# -------------------------
# RUN SERVER
# -------------------------
if __name__ == "__main__":
    print("🚀 OBS Stream Pilot Server Running...")
    app.run(host="0.0.0.0", port=5500, debug=True)