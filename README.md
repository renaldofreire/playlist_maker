# Poweramp Smart Playlist Generator

A CLI tool to automate the creation of `.m3u8` playlists for local music libraries based on Last.fm top tracks.

## Features
- **Smart Scanning**: Automatically identifies artist folders and normalizes their names.
- **Last.fm Integration**: Fetches top tracks for artists using the Last.fm API.
- **Fuzzy Matching**: Matches local audio files to Last.fm tracks using metadata and fuzzy string matching.
- **Poweramp Ready**: Generates `.m3u8` files with relative paths, optimized for Poweramp and other mobile players.

## Prerequisites
- Python 3.x
- Last.fm API credentials (API Key and Shared Secret)

## Installation
1. Clone the repository to your local machine.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Setup your environment variables:
   - Copy `.env.example` to `.env`.
   - Fill in your Last.fm API credentials.

## Usage
Run the generator by pointing it to your music library's root directory (where artist folders are located):
```bash
python main.py --path "/path/to/your/music"
```

### Arguments
- `--path`: (Required) Path to your music library.
- `--limit`: (Optional) Number of top tracks to fetch per artist (default: 15).
- `--threshold`: (Optional) Fuzzy matching threshold from 0 to 100 (default: 85).

## Project Structure
- `modules/`: Core logic modules (scanner, lastfm, track_matcher, playlist).
- `main.py`: Main CLI orchestrator.
- `requirements.txt`: Python dependencies.
- `.env.example`: Template for environment variables.
