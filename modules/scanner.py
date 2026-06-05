import os
import re

def get_artist_directories(base_path):
    """
    Returns a list of absolute paths to the first-level subdirectories in base_path.
    """
    try:
        entries = os.listdir(base_path)
        artist_dirs = [
            os.path.join(base_path, entry) 
            for entry in entries 
            if os.path.isdir(os.path.join(base_path, entry))
        ]
        return artist_dirs
    except Exception as e:
        print(f"Error reading directory {base_path}: {e}")
        return []

def normalize_artist_name(folder_name):
    """
    Cleans and formats the folder name to get a real artist name.
    Example: 'The Beatles (1960)' -> 'The Beatles'
    """
    # Remove content in parentheses or brackets (often years or extra info)
    name = re.sub(r'[\(\[].*?[\)\]]', '', folder_name)
    # Remove common prefix/suffix patterns if necessary (e.g., numbers at start)
    name = re.sub(r'^\d+\s*-\s*', '', name)
    # Strip whitespace and normalize
    return name.strip()
