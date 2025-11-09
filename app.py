import streamlit as st
import pandas as pd
import os
from spotify_client import SpotifyClient
from data_processing import build_track_dataframe, compute_mood_score
from utils import ensure_nltk_data

st.set_page_config(page_title="Spotify Mood Dashboard", layout="wide")
ensure_nltk_data()

st.title("🎧 Spotify Mood Dashboard")

client_id = st.sidebar.text_input("Spotify Client ID", value=os.getenv("SPOTIPY_CLIENT_ID", ""))
client_secret = st.sidebar.text_input("Spotify Client Secret", value=os.getenv("SPOTIPY_CLIENT_SECRET", ""), type="password")
playlist_input = st.sidebar.text_input("Playlist URL or ID")
limit = st.sidebar.slider("Track Limit", 10, 100, 50)

val_w = st.sidebar.slider("Valence Weight", 0.0, 1.0, 0.7)
eng_w = st.sidebar.slider("Energy Weight", 0.0, 1.0, 0.3)

if not client_id or not client_secret:
    st.error("Please enter your Spotify credentials.")
    st.stop()

if not playlist_input:
    st.warning("Enter a playlist URL or ID to begin.")
    st.stop()

if "playlist/" in playlist_input:
    try:
        playlist_id = playlist_input.split("playlist/")[1].split("?")[0]
    except:
        playlist_id = playlist_input
else:
    playlist_id = playlist_input

try:
    sp = SpotifyClient(client_id, client_secret)
    tracks = sp.get_playlist_tracks(playlist_id=playlist_id, limit=limit)
    ids = [t['id'] for t in tracks if t.get('id')]
    features = sp.get_audio_features(ids)
    df_tracks = build_track_dataframe(tracks, features)
    df_mood = compute_mood_score(df_tracks, val_w, eng_w)
    st.success("Playlist loaded successfully!")
except Exception as e:
    st.error(f"Failed to load playlist: {e}")
    st.stop()

st.metric("Tracks Loaded", len(df_mood))
st.dataframe(df_mood[["track_name", "artist_names", "valence", "energy", "mood_score", "mood_category"]])