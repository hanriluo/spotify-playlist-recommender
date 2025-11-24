from typing import List, Dict, Any, Tuple
from collections import Counter
import spotipy
import spotipy.exceptions

def extract_playlist_artist_data(
    items: List[Dict[str, Any]]
) -> Tuple[set, Counter]:
    song_ids = set()
    playlist_artist_ids: List[str] = []
    for item in items:
        track = item.get("track")
        if not track or track.get("is_local"):
            continue
        tid = track.get("id")
        if not tid:
            continue
        song_ids.add(tid)
        for a in track.get("artists", []):
            aid = a.get("id")
            if aid:
                playlist_artist_ids.append(aid)
    artist_counter = Counter(playlist_artist_ids)
    return song_ids, artist_counter

def compute_seed_artists(
    artist_counter: Counter, n_tracks: int
) -> Tuple[List[Tuple[str, int]], str, float, int]:
    artist_sorted = artist_counter.most_common()
    if not artist_sorted:
        raise ValueError("No artists found in playlist.")
    most_common_artist, main_count = artist_sorted[0]
    main_share = main_count / n_tracks
    n_artists = len(artist_counter)
    seed_number = int(n_tracks * 0.66)
    seed_number = max(3, min(seed_number, 20, n_artists))
    return artist_sorted, most_common_artist, main_share, seed_number

def expand_artist_graph(
    sp: spotipy.Spotify,
    artist_sorted: List[Tuple[str, int]],
    most_common_artist: str,
    main_share: float,
    seed_number: int,
) -> set:
    similar_artist_ids = set(a for a, _ in artist_sorted[:seed_number])
    def add_related(aid: str):
        try:
            related = sp.artist_related_artists(aid)
        except Exception:
            return
        for a in related.get("artists", []):
            rid = a.get("id")
            if rid:
                similar_artist_ids.add(rid)
    if main_share >= 0.8:
        # Very dominated by one artist
        add_related(most_common_artist)
    elif main_share <= 0.4:
        # Very diverse playlist
        for aid, _ in artist_sorted[:seed_number]:
            add_related(aid)
    else:
        # Mixed
        add_related(most_common_artist)
        others = [a for a, _ in artist_sorted if a != most_common_artist]
        take = max(1, len(others) // 2)
        for aid in others[:take]:
            add_related(aid)
    return similar_artist_ids

def gather_candidate_tracks(
    sp: spotipy.Spotify,
    similar_artist_ids: set,
    existing_song_ids: set,
    country: str = "US",
) -> Dict[str, Tuple[str, List[str], List[str]]]:
    candidate_tracks: Dict[str, Tuple[str, List[str], List[str]]] = {}
    for aid in similar_artist_ids:
        try:
            top = sp.artist_top_tracks(aid, country=country)
        except (spotipy.exceptions.SpotifyException, Exception):
            continue
        for tr in top.get("tracks", []):
            tid = tr.get("id")
            if not tid or tid in existing_song_ids:
                continue
            artist_objs = tr.get("artists", [])
            ids = [a.get("id") for a in artist_objs if a.get("id")]
            if not ids:
                continue
            if tid not in candidate_tracks:
                names = [a["name"] for a in artist_objs]
                candidate_tracks[tid] = (tr["name"], names, ids)
    return candidate_tracks

def score_candidates(
    candidate_tracks: Dict[str, Tuple[str, List[str], List[str]]],
    artist_counter: Counter,
    most_common_artist: str,
) -> List[Tuple[float, str]]:
    scores: List[Tuple[float, str]] = []
    for tid, (_, _, artist_ids) in candidate_tracks.items():
        s = 0.0
        for aid in artist_ids:
            s += artist_counter.get(aid, 0)
        if most_common_artist in artist_ids:
            s *= 1.5
        if s > 0:
            s += 0.2
        scores.append((s, tid))
    scores.sort(reverse=True, key=lambda x: x[0])
    return scores

def recommend_for_playlist(
    sp: spotipy.Spotify,
    playlist_items: List[Dict[str, Any]],
    max_recommendations: int = 10,
) -> List[Dict[str, Any]]:
    song_ids, artist_counter = extract_playlist_artist_data(playlist_items)
    if not song_ids:
        return []
    n_tracks = len(song_ids)
    artist_sorted, most_common_artist, main_share, seed_number = compute_seed_artists(
        artist_counter, n_tracks
    )
    similar_artist_ids = expand_artist_graph(
        sp, artist_sorted, most_common_artist, main_share, seed_number
    )
    candidate_tracks = gather_candidate_tracks(
        sp, similar_artist_ids, existing_song_ids=song_ids
    )
    if not candidate_tracks:
        return []
    scored = score_candidates(candidate_tracks, artist_counter, most_common_artist)
    recommendations: List[Dict[str, Any]] = []
    for score, tid in scored[:max_recommendations]:
        track_name, artist_names, _ = candidate_tracks[tid]
        recommendations.append(
            {
                "track_id": tid,
                "track_name": track_name,
                "artist_names": artist_names,
                "score": score,
            }
        )
    return recommendations