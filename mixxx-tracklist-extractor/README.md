# Mixxx Tracklist Exporter

## Overview
This script exports a tracklist from the database of [Mixxx](https://mixxx.org/), the open-source DJ software. It finds the history playlists Mixxx recorded on a given date and writes each one's tracks to a text file.

## Requirements
- Python 3
- `requests` (for MusicBrainz lookups)
- `termcolor` (for colored terminal output)

Install them with:
```sh
pip install -r requirements.txt
```

## Usage
1. Run the script:
   ```sh
   python tracklist_exporter.py
   ```
2. Enter the database path when prompted, or press Enter to use the default: `%USERPROFILE%\Local Settings\Application Data\Mixxx\mixxxdb.sqlite`.
3. Enter the set date in `YYYY-MM-DD` format, or press Enter to use today's date.
4. If Mixxx recorded more than one history playlist that day, the script lists them with their ID, name, creation time and track count. Enter a number to export one, or `all` to export every one.

## What the script does
- Reads history playlists (`hidden = 2` in the `playlists` table) whose creation date matches the date you entered.
- Lists their tracks in play order.
- If a track has no artist, it looks the title up on [MusicBrainz](https://musicbrainz.org/) and uses the first artist it finds. If the lookup fails, it writes `Unknown Artist`.
- Replaces underscores with spaces and title-cases artist and track names, except names in all caps.

## Output
The script saves the tracklist in the current directory:
- `tracklist_<date>.txt` when you export a single playlist.
- `tracklist_<date>_playlist_<id>.txt` for each playlist when you choose `all`.

Example:
```
Tracklist:
Artist 1 - Track 1
Artist 2 - Track 2
...
```
