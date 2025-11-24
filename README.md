# Spotify Playlist Recommender

A modular Python package and CLI tool that analyzes one of your Spotify playlists and recommends new tracks.  
This project is designed to be clean, reusable, and secure (no secrets stored in code).

## Spotify API Setup (REQUIRED)

This project uses the Spotify Web API.  
Before running the CLI, you **must** export your Spotify app credentials as environment variables.

### 1. Create a Spotify Developer App

1. Go to the Spotify Developer Dashboard:  
   https://developer.spotify.com/dashboard
2. Create an app (or open an existing one)
3. Copy your **Client ID** and **Client Secret**
4. Add this Redirect URI in your Spotify app settings:  
   ```
   http://127.0.0.1:9090/callback
   ```

### 2. Export your credentials in the terminal

```bash
export SPOTIFY_CLIENT_ID="your-client-id"
export SPOTIFY_CLIENT_SECRET="your-client-secret"
export SPOTIFY_REDIRECT_URI="http://127.0.0.1:9090/callback"
```

### 3. Verify that they exported correctly

```bash
echo $SPOTIFY_CLIENT_ID
echo $SPOTIFY_CLIENT_SECRET
echo $SPOTIFY_REDIRECT_URI
```

If any of these print nothing, the CLI will not work.

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/<your-username>/spotify-playlist-recommender.git
cd spotify-playlist-recommender

python -m venv .venv
source .venv/bin/activate   # macOS / Linux
# .venv\Scripts\activate    # Windows

pip install -r requirements.txt
pip install -e .
```
