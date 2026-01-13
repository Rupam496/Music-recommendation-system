import streamlit as st
import pandas as pd
import random

st.set_page_config(layout="wide", page_title="Spotify UI Clone")

# Load dataset if exists
try:
    df = pd.read_csv("real_songs_with_mood.csv")
except:
    df = pd.DataFrame({"title": [], "artist": [], "mood": []})

# -----------------------------------------------------------
# Inject Spotify CSS + HTML
# -----------------------------------------------------------

st.markdown("""
<style>

body {
    background-color: #000;
}

.sidebar .sidebar-content {
    background-color: #000000 !important;
}

.css-1d391kg { 
    background-color: #121212 !important; 
}

.navbar {
    background-color: #121212;
    padding: 15px 20px;
    font-size: 22px;
    font-weight: 700;
    color: white;
    border-bottom: 1px solid #222;
}

.sidebar-title {
    font-size: 26px;
    color: white;
    font-weight: 800;
}

.sidebar-item {
    font-size: 18px;
    color: #b3b3b3;
    padding: 8px 0;
    cursor: pointer;
}

.sidebar-item:hover {
    color: white;
}

.content-area {
    padding: 20px;
    background-color: #121212;
    border-radius: 10px;
    color: white;
}

.song-card {
    background-color: #181818;
    padding: 20px;
    border-radius: 10px;
    margin-top: 15px;
    border: 1px solid #282828;
}

.song-card:hover {
    background-color: #242424;
}

.song-title {
    font-size: 22px;
    font-weight: 700;
}

.song-artist {
    font-size: 16px;
    color: #b3b3b3;
}

.spotify-btn {
    background-color: #1DB954;
    border: none;
    padding: 12px 25px;
    color: black;
    border-radius: 25px;
    font-weight: 700;
    cursor: pointer;
    font-size: 16px;
}

.spotify-btn:hover {
    background-color: #1ed760;
}

.feedback-btn {
    background-color: #181818 !important;
    border-radius: 50%;
    height: 60px !important;
    width: 60px !important;
    font-size: 26px !important;
    border: 2px solid #1DB954 !important;
}

.bottom-player {
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    background-color: #181818;
    padding: 15px 30px;
    display: flex;
    align-items: center;
    border-top: 1px solid #282828;
}

.bottom-player-text {
    color: white;
    font-weight: 600;
    font-size: 17px;
    margin-left: 10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------
# Spotify SIDEBAR CLONE
# -----------------------------------------------------------

with st.sidebar:
    st.markdown("<div class='sidebar-title'>Spotify</div>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-item'>Home</div>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-item'>Search</div>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-item'>Your Library</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-item'>Create Playlist</div>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-item'>Liked Songs</div>", unsafe_allow_html=True)

# -----------------------------------------------------------
# MAIN CONTENT
# -----------------------------------------------------------

st.markdown("<div class='navbar'>MoodTunes — Spotify Clone</div>", unsafe_allow_html=True)

st.markdown("<div class='content-area'>", unsafe_allow_html=True)
st.markdown("## Select Your Mood 🎭")

col1, col2 = st.columns(2)

with col1:
    st.write("Upload your face image (coming soon!)")
    st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

with col2:
    selected_mood = st.selectbox("Choose Mood", ["sad", "happy", "energetic", "calm", "angry"])

st.markdown("## Your Recommended Song 🎧")

if st.button("Get Demo Song", use_container_width=True):
    if len(df) > 0:
        song = df.sample(1).iloc[0]

        st.markdown("<div class='song-card'>", unsafe_allow_html=True)
        st.markdown(f"<div class='song-title'>{song['title']}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='song-artist'>{song['artist']}</div>", unsafe_allow_html=True)
        st.write(f"Category: `{song.get('category','N/A')}`")
        st.write(f"Detected Mood: `{song.get('mood','N/A')}`")
        st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------------------------------------
# BOTTOM PLAYER BAR (Spotify Clone)
# -----------------------------------------------------------

st.markdown("""
    <div class='bottom-player'>
        <span class='bottom-player-text'>🎵 No song playing — UI Demo</span>
    </div>
""", unsafe_allow_html=True)
