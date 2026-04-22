from flask import Flask, jsonify, request
from flask_cors import CORS
import obsws_python as obs

app = Flask(__name__)
CORS(app)

client = None  # Global OBS client


# -------------------------
# HELPER FUNCTIONS
# -------------------------

def check_connection():
    if client is None:
        return False, jsonify({"success": False, "error": "Not connected to OBS"})
    return True, None


def success(msg, data=None):
    return jsonify({
        "success": True,
        "message": msg,
        "data": data or {}
    })


def failure(msg):
    return jsonify({
        "success": False,
        "error": msg
    }), 500


# -------------------------
# CONNECT TO OBS
# -------------------------

@app.route("/connect", methods=["POST"])
def connect():
    global client
    data = request.get_json()

    try:
        host = data.get("host")
        port = int(data.get("port"))
        password = data.get("password")

        client = obs.ReqClient(host=host, port=port, password=password)

        return success("Connected to OBS")

    except Exception as e:
        client = None
        return failure(str(e))


# -------------------------
# RECORDING
# -------------------------

@app.route("/start_recording")
def start_recording():
    ok, err = check_connection()
    if not ok: return err

    try:
        client.start_record()
        return success("Recording Started")
    except Exception as e:
        return failure(str(e))


@app.route("/stop_recording")
def stop_recording():
    ok, err = check_connection()
    if not ok: return err

    try:
        client.stop_record()
        return success("Recording Stopped")
    except Exception as e:
        return failure(str(e))


@app.route("/pause_recording")
def pause_recording():
    ok, err = check_connection()
    if not ok: return err

    try:
        client.pause_record()
        return success("Recording Paused")
    except Exception as e:
        return failure(str(e))


@app.route("/resume_recording")
def resume_recording():
    ok, err = check_connection()
    if not ok: return err

    try:
        client.resume_record()
        return success("Recording Resumed")
    except Exception as e:
        return failure(str(e))


# -------------------------
# STREAMING
# -------------------------

@app.route("/start_stream")
def start_stream():
    ok, err = check_connection()
    if not ok: return err

    try:
        client.start_stream()
        return success("Streaming Started")
    except Exception as e:
        return failure(str(e))


@app.route("/stop_stream")
def stop_stream():
    ok, err = check_connection()
    if not ok: return err

    try:
        client.stop_stream()
        return success("Streaming Stopped")
    except Exception as e:
        return failure(str(e))


# -------------------------
# SCENES
# -------------------------

@app.route("/list_scenes")
def list_scenes():
    ok, err = check_connection()
    if not ok: return err

    try:
        scenes = client.get_scene_list()
        names = [s["sceneName"] for s in scenes.scenes]
        return success("Scenes fetched", names)
    except Exception as e:
        return failure(str(e))


@app.route("/create_scene", methods=["POST"])
def create_scene():
    ok, err = check_connection()
    if not ok: return err

    try:
        name = request.json.get("scene")
        client.create_scene(name)
        return success(f"Scene '{name}' created")
    except Exception as e:
        return failure(str(e))


@app.route("/switch_scene", methods=["POST"])
def switch_scene():
    ok, err = check_connection()
    if not ok: return err

    try:
        name = request.json.get("scene")
        client.set_current_program_scene(name)
        return success(f"Switched to '{name}'")
    except Exception as e:
        return failure(str(e))


@app.route("/delete_scene", methods=["POST"])
def delete_scene():
    ok, err = check_connection()
    if not ok: return err

    try:
        name = request.json.get("scene")
        client.remove_scene(name)
        return success(f"Deleted '{name}'")
    except Exception as e:
        return failure(str(e))


# -------------------------
# AUDIO
# -------------------------

@app.route("/set_volume", methods=["POST"])
def set_volume():
    ok, err = check_connection()
    if not ok: return err

    try:
        source = request.json.get("source")
        volume = float(request.json.get("volume"))

        client.set_input_volume(source, volume)
        return success(f"Volume set to {volume}")
    except Exception as e:
        return failure(str(e))


@app.route("/mute", methods=["POST"])
def mute():
    ok, err = check_connection()
    if not ok: return err

    try:
        source = request.json.get("source")
        state = bool(request.json.get("mute"))

        client.set_input_mute(source, state)
        return success(f"Mute set to {state}")
    except Exception as e:
        return failure(str(e))


# -------------------------
# CAMERA
# -------------------------

@app.route("/add_camera", methods=["POST"])
def add_camera():
    ok, err = check_connection()
    if not ok: return err

    try:
        scene = request.json.get("scene")
        name = request.json.get("name")

        client.create_input(scene, name, "dshow_input", {}, True)
        return success("Camera Added")
    except Exception as e:
        return failure(str(e))


# -------------------------
# HEALTH CHECK
# -------------------------

@app.route("/")
def home():
    return jsonify({
        "status": "OBS Controller API Running",
        "connected": client is not None
    })


# -------------------------
# SERVER
# -------------------------

if __name__ == "__main__":
    print("🚀 OBS Stream Pilot Server Running...")
    app.run(host="0.0.0.0", port=5500, debug=True)