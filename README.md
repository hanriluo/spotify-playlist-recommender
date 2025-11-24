# Spotify Playlist Recommender

A modular Python package and CLI tool that analyzes one of your Spotify playlists and recommends new tracks.
This project is designed to be clean, reusable, and secure (no secrets stored in code).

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