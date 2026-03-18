import obsws_python as obs

try:
    client = obs.ReqClient(host="localhost", port=4455, password="cocobaby@130306")
    print("Connected to OBS successfully!")
except Exception as e:
    print("Connection failed:", e)