import logging
import string
from pathlib import Path

from serato_tools.crate import Crate
from serato_tools.library import Library, split_crate_name
from serato_tools.usb_export import copy_crates_to_usb

from crate_picker import pick_crates

EXCLUDED_CRATES = {"recorded"}  # lowercase for case-insensitive comparison
SMART_SUFFIX = " (smart)"


def get_crate_files(library: Library) -> dict[str, Path]:
    """Map each crate's tree path, e.g. 'Bodiem666%%#UKG%%2-Step', to its file. Smart crates are marked."""
    crates = {}
    for file in library.crate_files:
        if file.stem.lower() in EXCLUDED_CRATES:
            continue
        # smart crates use their own separator; normalize so they share the picker's tree
        path = Crate.SUBCRATE_SEPARATOR.join(split_crate_name(file.stem))
        if file.suffix != Crate.EXTENSION:
            path += SMART_SUFFIX
        crates[path] = file
    return crates


def expand_selection(selected: list[str], crates: dict[str, Path]) -> list[Path]:
    """A ticked parent stands for itself and every subcrate under it."""
    sep = Crate.SUBCRATE_SEPARATOR
    return [file for path, file in crates.items()
            if any(path == s or path.startswith(s + sep) for s in selected)]


def validate_drive(letter: str) -> Path:
    """Uppercase and verify the drive exists, listing available drives if not."""
    letter = letter.upper()
    if not (drive := Path(f"{letter}:\\")).exists():
        available = [l for l in string.ascii_uppercase if Path(f"{l}:\\").exists()]
        raise SystemExit(f"Drive {letter}: not found. Available drives: {', '.join(available)}")
    return drive


def ask_yes_no(prompt: str) -> bool:
    return input(f"{prompt} [y/N]: ").strip().lower() in ("y", "yes")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    library = Library()
    crates = get_crate_files(library)
    selected = pick_crates(list(crates))
    if selected is None:
        raise SystemExit("Cancelled.")
    if not selected:
        raise SystemExit("No crates selected.")

    crate_files = expand_selection(selected, crates)
    print("Exporting:", *(f"  {p.replace('%%', ' > ')}" for p in selected), sep="\n")

    while not (root_crate := input("\nRoot crate name (required): ").strip()):
        print("Please enter a non-empty root crate name.")

    drive = validate_drive(input("USB drive letter (default: D): ").strip() or "D")
    delete_unused = ask_yes_no("Delete tracks on the drive that are no longer in the exported crates?")

    copy_crates_to_usb(
        crate_files,
        library=library,
        dest_drive_root=drive,
        dest_root_crate=root_crate,
        delete_unused_tracks=delete_unused,
    )
    print("\nDone.")
