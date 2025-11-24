import os
import logging
import spotipy
from spotipy.oauth2 import SpotifyOAuth

logging.getLogger("spotipy.client").setLevel(logging.CRITICAL)
logging.getLogger("spotipy").setLevel(logging.CRITICAL)
SCOPE = "playlist-read-private playlist-read-collaborative user-library-read"

def get_spotify_client() -> spotipy.Spotify:
    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
    redirect_uri = os.getenv("SPOTIFY_REDIRECT_URI", "http://127.0.0.1:9090/callback")
    if not client_id or not client_secret:
        raise RuntimeError(
            "Spotify credentials not set. Please set SPOTIFY_CLIENT_ID and "
            "SPOTIFY_CLIENT_SECRET as environment variables."
        )
    sp = spotipy.Spotify(
        auth_manager=SpotifyOAuth(
            client_id=client_id,
            client_secret=client_secret,
            redirect_uri=redirect_uri,
            scope=SCOPE,
            open_browser=True,
        )
    )
    return sp