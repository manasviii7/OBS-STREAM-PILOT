import streamlit as st

# Correct imports as per your file/module names
from start_recording import start_recording
from stop_recording import stop_recording
from start_streaming import start_streaming
from stop_streaming import stop_streaming
from switch_scene import switch_scene
from create_scene import create_scene
from deletescene import deletescene
from addsourcetoscene import addsourcetoscene
from deletesource import deletesource
from addfiltertoasource import addfiltertoasource
from removefilter import removefilter
from media_source_play import media_source_play
from media_source_stop import media_source_stop
from set_volume import set_volume
from toggle_mute_audio_source import toggle_mute_audio_source

st.title("🎛️ OBS Streampilot Controller Dashboard")
st.write("Control your OBS Studio setup from a web dashboard (powered by Streamlit & obsws_python)")

st.header("🎬 Recording & Streaming")
col1, col2 = st.columns(2)
with col1:
    if st.button("▶️ Start Recording"):
        start_recording()
    if st.button("📡 Start Streaming"):
        start_streaming()
with col2:
    if st.button("⏹️ Stop Recording"):
        stop_recording()
    if st.button("🛑 Stop Streaming"):
        stop_streaming()

st.divider()
st.header("🖥️ Scene & Source Management")

scene_name = st.text_input("Scene Name", value="Scene 1")
source_name = st.text_input("Source Name", value="My_Camera")

if st.button("🔀 Switch Scene"):
    switch_scene(scene_name)

if st.button("➕ Create Scene"):
    create_scene(scene_name)

if st.button("🗑️ Remove Scene"):
    deletescene(scene_name)

if st.button("➕ Add Source"):
    addsourcetoscene(scene_name, source_name)

if st.button("🗑️ Remove Source"):
    deletesource(source_name)

st.divider()
st.header("🎨 Filters & Effects")
if st.button("Add Grayscale Filter"):
    addfiltertoasource(source_name)
if st.button("Remove Grayscale Filter"):
    removefilter(source_name)

st.divider()
st.header("🎵 Media Controls")
if st.button("▶️ Play Media"):
    media_source_play(source_name)
if st.button("⏹️ Stop Media"):
    media_source_stop(source_name)

st.divider()
st.header("🔊 Audio Controls")
volume = st.slider("Volume (0.0 to 1.0)", min_value=0.0, max_value=1.0, step=0.01, value=0.5)
if st.button("Set Volume"):
    set_volume(source_name, volume)

if st.button("Toggle Mute"):
    toggle_mute_audio_source(source_name)
