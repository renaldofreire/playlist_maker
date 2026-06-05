import argparse
import os
from modules import scanner, lastfm, track_matcher, playlist

def main():
    parser = argparse.ArgumentParser(description="Poweramp Smart Playlist Generator")
    parser.add_argument("--path", required=True, help="Path to your music library (artist folders)")
    parser.add_argument("--limit", type=int, default=15, help="Number of top tracks to fetch (default: 15)")
    parser.add_argument("--threshold", type=int, default=85, help="Matching threshold (0-100, default: 85)")
    
    args = parser.parse_args()
    base_path = os.path.abspath(args.path)

    if not os.path.isdir(base_path):
        print(f"Error: Path '{base_path}' is not a directory.")
        return

    artist_dirs = scanner.get_artist_directories(base_path)
    print(f"Found {len(artist_dirs)} artist directories.")

    for artist_dir in artist_dirs:
        folder_name = os.path.basename(artist_dir)
        artist_name = scanner.normalize_artist_name(folder_name)
        
        print(f"\nProcessing artist: {artist_name} (folder: {folder_name})")
        
        top_tracks = lastfm.get_top_tracks(artist_name, limit=args.limit)
        if not top_tracks:
            print(f"No top tracks found for {artist_name}. Skipping.")
            continue
            
        print(f"Fetched {len(top_tracks)} top tracks from Last.fm.")
        
        local_files = track_matcher.get_local_audio_files(artist_dir)
        if not local_files:
            print(f"No local audio files found in {artist_dir}. Skipping.")
            continue
            
        matched_files = track_matcher.match_tracks(local_files, top_tracks, threshold=args.threshold)
        
        if matched_files:
            playlist.generate_m3u8(artist_dir, matched_files)
        else:
            print(f"No matches found for {artist_name}.")

if __name__ == "__main__":
    main()
