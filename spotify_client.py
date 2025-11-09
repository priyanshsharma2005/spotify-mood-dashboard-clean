import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

class SpotifyClient:
    def __init__(self, client_id, client_secret):
        auth_manager = SpotifyClientCredentials(client_id, client_secret)
        self.sp = spotipy.Spotify(auth_manager=auth_manager)

    def get_playlist_tracks(self, playlist_id, limit=50):
        tracks = []
        offset = 0
        while len(tracks) < limit:
            chunk = self.sp.playlist_items(playlist_id, offset=offset, additional_types=["track"])
            items = chunk.get("items", [])
            if not items:
                break
            tracks.extend([item["track"] for item in items if item.get("track")])
            offset += len(items)
        return tracks[:limit]

    def get_audio_features(self, track_ids):
        return self.sp.audio_features(track_ids)