import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode


st.title("🎙️ Voice Test")

st.write("Click START and speak into your microphone.")

webrtc_streamer(
    key="voice-test",
    mode=WebRtcMode.SENDONLY,
    media_stream_constraints={
        "audio": True,
        "video": False,
    },
)