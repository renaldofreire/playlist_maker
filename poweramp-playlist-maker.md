# Objective
Implementar o Poweramp Smart Playlist Generator, uma ferramenta CLI em Python que automatiza a criação de playlists `.m3u8` para bibliotecas locais de música baseando-se nas faixas mais tocadas do Last.fm.

# Key Files & Context
- `poweramp_playlist_maker/main.py`: Orquestrador principal e CLI.
- `poweramp_playlist_maker/requirements.txt`: Dependências Python.
- `poweramp_playlist_maker/.env.example`: Template para chaves da API do Last.fm.
- `poweramp_playlist_maker/modules/scanner.py`: Varredura de diretórios e normalização de nomes de artistas.
- `poweramp_playlist_maker/modules/lastfm.py`: Integração com a API do Last.fm usando `pylast`.
- `poweramp_playlist_maker/modules/track_matcher.py`: Extração de metadados (`mutagen`) e correspondência difusa (`thefuzz`).
- `poweramp_playlist_maker/modules/playlist.py`: Geração do arquivo `.m3u8`.

# Implementation Steps

1.  **Estrutura Inicial e Dependências**
    - Criar a pasta `poweramp_playlist_maker` e subpasta `modules`.
    - Definir `requirements.txt` com: `python-dotenv`, `pylast`, `mutagen`, `thefuzz`, `python-Levenshtein`.
    - Criar `.env.example` com as variáveis necessárias para o Last.fm.

2.  **Módulo: `scanner.py`**
    - `get_artist_directories(base_path)`: Retorna os subdiretórios de primeiro nível.
    - `normalize_artist_name(folder_name)`: Limpa e formata o nome da pasta usando Regex para descobrir o nome real do artista.

3.  **Módulo: `lastfm.py`**
    - Configurar cliente `pylast` autenticado (chaves do `.env`).
    - `get_top_tracks(artist_name, limit=15)`: Retorna lista das faixas mais populares do artista em minúsculas para facilitar o matching.

4.  **Módulo: `track_matcher.py`**
    - `get_local_audio_files(artist_dir)`: Busca arquivos de áudio recursivamente (mp3, flac, etc).
    - `extract_track_title(file_path)`: Lê a tag de título usando `mutagen`.
    - `match_tracks(local_files, top_tracks, threshold=85)`: Compara os títulos usando `thefuzz` e retorna os caminhos dos arquivos correspondentes.

5.  **Módulo: `playlist.py`**
    - `generate_m3u8(artist_dir, matched_files, playlist_name="Top_Tracks.m3u8")`: Cria o arquivo de playlist.
    - Garante a formatação `#EXTM3U` e converte os caminhos absolutos dos arquivos para caminhos relativos em relação à raiz do artista.

6.  **Orquestrador: `main.py`**
    - Usa `argparse` para o argumento `--path`.
    - Inicializa o fluxo: para cada diretório de artista detectado pelo scanner, busca as top tracks, faz o matching com arquivos locais e gera a playlist.

# Verification & Testing
- Criar uma estrutura de pastas de teste simples.
- Executar a CLI contra a pasta de teste e verificar a geração dos arquivos `.m3u8`.
- Validar se os caminhos no arquivo gerado são relativos.
