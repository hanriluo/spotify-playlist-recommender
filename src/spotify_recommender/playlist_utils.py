from typing import List, Dict, Any
import spotipy

def get_user_playlists(sp: spotipy.Spotify, user_only: bool = True) -> List[Dict[str, Any]]:
    me = sp.current_user()
    user_id = me["id"]
    playlists = []
    results = sp.current_user_playlists(limit=50)
    while True:
        playlists.extend(results["items"])
        if results.get("next"):
            results = sp.next(results)
        else:
            break
    if user_only:
        playlists = [pl for pl in playlists if pl["owner"]["id"] == user_id]
    return playlists

def get_playlist_tracks(sp: spotipy.Spotify, playlist_id: str) -> List[Dict[str, Any]]:
    tracks = []
    results = sp.playlist_tracks(playlist_id, limit=100)
    while True:
        tracks.extend(results["items"])
        if results.get("next"):
            results = sp.next(results)
        else:
            break
    return tracks
