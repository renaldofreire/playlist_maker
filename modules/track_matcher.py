import os
from mutagen import File
from thefuzz import fuzz

def get_local_audio_files(artist_dir):
    """
    Recursively find all audio files in the artist directory.
    """
    audio_extensions = ('.mp3', '.flac', '.m4a', '.ogg', '.wav')
    audio_files = []
    for root, _, files in os.walk(artist_dir):
        for file in files:
            if file.lower().endswith(audio_extensions):
                audio_files.append(os.path.join(root, file))
    return audio_files

def extract_track_title(file_path):
    """
    Extracts the track title from metadata. Returns file name without extension if tag is missing.
    """
    try:
        audio = File(file_path, easy=True)
        if audio and 'title' in audio:
            return audio['title'][0].lower()
    except Exception as e:
        print(f"Error reading tags for {file_path}: {e}")
    
    # Fallback to filename
    base_name = os.path.basename(file_path)
    return os.path.splitext(base_name)[0].lower()

def match_tracks(local_files, top_tracks, threshold=85):
    """
    Matches local files to top tracks and returns a list of matched file paths.
    Returns files in the order of top_tracks.
    """
    matched_files = []
    
    # Pre-extract titles for all local files to avoid repeated reads
    local_data = []
    for f in local_files:
        local_data.append({
            'path': f,
            'title': extract_track_title(f)
        })

    for top_track in top_tracks:
        best_match = None
        highest_score = 0
        
        for local in local_data:
            score = fuzz.ratio(top_track, local['title'])
            if score > highest_score and score >= threshold:
                highest_score = score
                best_match = local['path']
        
        if best_match:
            matched_files.append(best_match)
            
    return matched_files
