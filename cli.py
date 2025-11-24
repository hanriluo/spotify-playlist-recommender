from spotify_recommender import (
    get_spotify_client,
    get_user_playlists,
    get_playlist_tracks,
    recommend_for_playlist,
)

def main():
    sp = get_spotify_client()
    me = sp.current_user()
    user_name = me.get("display_name", me.get("id", "Unknown user"))
    print(f"Logged in as: {user_name}")
    playlists = get_user_playlists(sp, user_only=True)
    if not playlists:
        print("You don't have any playlists.")
        return
    print("\nYour playlists:")
    for i, pl in enumerate(playlists):
        name = pl["name"]
        total = pl["tracks"]["total"]
        print(f"{i:2d}. {name} ({total} tracks)")
    choice = input("\nEnter the number of the playlist you want recommendations for: ").strip()
    try:
        idx = int(choice)
        chosen = playlists[idx]
    except (ValueError, IndexError):
        print("Invalid choice.")
        return
    playlist_id = chosen["id"]
    playlist_name = chosen["name"]
    print(f"\nYou chose: {playlist_name}\n")
    items = get_playlist_tracks(sp, playlist_id)
    if not items:
        print("Playlist has no usable tracks.")
        return
    recommendations = recommend_for_playlist(sp, items, max_recommendations=10)
    if not recommendations:
        print("No recommendations found.")
        return
    print(f"Recommended tracks to add to '{playlist_name}':\n")
    for rec in recommendations:
        track_name = rec["track_name"]
        artists = ", ".join(rec["artist_names"])
        score = rec["score"]
        print(f"- {track_name} — {artists} (score: {score:.2f})")

if __name__ == "__main__":
    main()