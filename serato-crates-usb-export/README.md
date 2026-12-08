# Serato Crate Export Script

This script exports selected Serato crates to a USB drive using [`serato-tools`](https://pypi.org/project/serato-tools/). You choose the crates from an interactive tree in the terminal.

## Requirements

- Python 3.12+
- serato-tools 7.x (reads your library and does the export)
- windows-curses (Windows only, for the crate picker)

Install them with:

```bash
pip install -r requirements.txt
```

## Files

- `export.py` is the main script.
- `crate_picker.py` is the interactive crate tree. It must sit in the same folder as `export.py`.

## What the script does

1. Reads your crates and smart crates from your Serato library (`~/Music/_Serato_`).
2. Filters out unwanted crates (e.g. `Recorded`).
3. Shows your crates as a tree so you can pick which ones to export. Smart crates are marked `(smart)`.
4. Checks that the USB drive exists. If it doesn't, it lists the drives it can see and exits.
5. Exports the selected crates to the drive, inside the root crate you named:
   - Every track is copied into one `Tracks` folder on the drive, with a progress bar. Tracks already on the drive and unchanged are skipped, so re-exporting is fast.
   - Serato Stems files next to a track are copied with it.
   - Smart crates become regular crates holding their current tracks, since Serato can't use smart crates on a drive.
   - Your crate order and collapsed crates carry over.
   - The drive's crates and database are replaced with the export. Its `History` is kept.
   - Missing track files are skipped and logged.

## Usage

1. Run the script:

```bash
python export.py
```

2. Pick your crates in the tree, then press **Enter**.
3. Enter the root crate name when prompted (required).
4. Enter the USB drive letter when prompted (press Enter for `D`).
5. Choose whether to delete tracks on the drive that are no longer in any exported crate (default: no).

You can run it while Serato is open, but it exports the library as Serato last saved it.

### Crate picker keys

| Key | Action |
| --- | --- |
| ↑ / ↓ (or `k` / `j`) | Move |
| PgUp / PgDn | Jump a page |
| Space | Tick or untick a crate and everything under it |
| → (or `l`) | Expand a crate |
| ← (or `h`) | Collapse a crate, or jump to its parent |
| `a` / `n` | Select all / none |
| `e` / `c` | Expand all / collapse all |
| Enter | Export the selection |
| `q` / Esc | Cancel |

A crate shows `[x]` when it and everything under it are selected, and `[~]` when only some of its subcrates are.

## Notes

- Ticking a parent crate exports all of its subcrates too.
- The script **excludes** the `Recorded` crate automatically.
- To skip more crates (e.g. `Serato Stems`), add their names in lowercase to `EXCLUDED_CRATES` at the top of `export.py`.
- You can try the picker on its own with `python crate_picker.py`. It lists your library's crates and prints what you selected.
