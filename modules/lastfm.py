import os
import pylast
from dotenv import load_dotenv

load_dotenv()

def get_lastfm_network():
    api_key = os.getenv("LASTFM_API_KEY")
    api_secret = os.getenv("LASTFM_API_SECRET")
    username = os.getenv("LASTFM_USERNAME")
    password_hash = os.getenv("LASTFM_PASSWORD_HASH")

    if not api_key or not api_secret:
        raise ValueError("LASTFM_API_KEY and LASTFM_API_SECRET must be set in .env")

    return pylast.LastFMNetwork(
        api_key=api_key,
        api_secret=api_secret,
        username=username,
        password_hash=password_hash
    )

def get_top_tracks(artist_name, limit=15):
    """
    Returns a list of top track titles for the given artist name.
    """
    try:
        network = get_lastfm_network()
        artist = network.get_artist(artist_name)
        top_tracks = artist.get_top_tracks(limit=limit)
        # Extract the title and convert to lowercase for easier matching
        return [track.item.get_name().lower() for track in top_tracks]
    except Exception as e:
        print(f"Error fetching top tracks for artist '{artist_name}': {e}")
        return []
