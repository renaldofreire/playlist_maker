import os

def generate_m3u8(artist_dir, matched_files, playlist_name="Top_Tracks.m3u8"):
    """
    Creates an .m3u8 playlist file in the artist_dir with relative paths to matched_files.
    """
    playlist_path = os.path.join(artist_dir, playlist_name)
    
    try:
        with open(playlist_path, 'w', encoding='utf-8') as f:
            f.write("#EXTM3U\n")
            for file_path in matched_files:
                # Calculate the relative path from the artist_dir to the file
                rel_path = os.path.relpath(file_path, artist_dir)
                f.write(f"{rel_path}\n")
        print(f"Playlist generated: {playlist_path}")
        return playlist_path
    except Exception as e:
        print(f"Error generating playlist in {artist_dir}: {e}")
        return None
