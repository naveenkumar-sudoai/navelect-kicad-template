#!/usr/bin/env python3
"""Import the LCSC parts listed in components.txt into this KiCad project.

Can be run from anywhere: the script always works on the project folder that
contains it (the folder above scripts/). Exits non-zero if any part fails.
"""
import os
import subprocess
import sys
from pathlib import Path

COMPONENTS_FILE = "components.txt"
PROJECT_NAME = "Navelect_Board"
LIB_DIR = "libs"


def project_root() -> Path:
    """Return the KiCad project folder that owns this script."""
    script_dir = Path(__file__).resolve().parent
    # Normal layout is <project>/scripts/import_lcsc.py; fall back to the
    # script's own folder so it still works if it is moved to the project root.
    root = script_dir.parent if script_dir.name == "scripts" else script_dir
    if not any(root.glob("*.kicad_pro")):
        sys.exit(
            f"Error: no .kicad_pro found in {root}.\n"
            "This script belongs inside a Navelect project. Create one with "
            "scripts/new_project.sh and run the copy in <project>/scripts/."
        )
    return root


def main():
    os.chdir(project_root())

    if not os.path.exists(COMPONENTS_FILE):
        print(f"Error: {COMPONENTS_FILE} not found.")
        sys.exit(1)

    os.makedirs(f"{LIB_DIR}/{PROJECT_NAME}.pretty", exist_ok=True)
    os.makedirs(f"{LIB_DIR}/{PROJECT_NAME}.3dshapes", exist_ok=True)

    with open(COMPONENTS_FILE, "r") as f:
        lcsc_ids = [line.strip() for line in f if line.strip()]

    if not lcsc_ids:
        print(f"No LCSC part numbers found in {COMPONENTS_FILE}.")
        return

    print(f"Found {len(lcsc_ids)} components to import.")
    failed = []

    for lcsc_id in lcsc_ids:
        print(f"Importing {lcsc_id}...")
        output_prefix = f"{LIB_DIR}/{PROJECT_NAME}"
        cmd = [
            "easyeda2kicad",
            "--full",
            f"--lcsc_id={lcsc_id}",
            f"--output={output_prefix}",
            "--overwrite",
        ]

        try:
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"  Successfully imported {lcsc_id}")
        except subprocess.CalledProcessError as e:
            failed.append(lcsc_id)
            error = e.stderr.decode(errors="replace").strip()
            print(f"  Failed to import {lcsc_id}. Error: {error}")
        except FileNotFoundError:
            print("  Error: 'easyeda2kicad' command not found. Make sure it is installed.")
            sys.exit(1)

    if failed:
        print(
            f"\n{len(failed)} of {len(lcsc_ids)} parts failed to import: "
            f"{' '.join(failed)}"
        )
        print("For rate limits (HTTP 403/429), retry with scripts/slow_import.py.")
        sys.exit(1)

    print(f"\nAll {len(lcsc_ids)} parts imported successfully.")


if __name__ == "__main__":
    main()
