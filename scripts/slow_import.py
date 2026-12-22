#!/usr/bin/env python3
"""Paced wrapper around scripts/import_lcsc.py. Run from the project root.
   python scripts/slow_import.py [--start-at C36658]
Imports one part at a time, pauses between parts, backs off on HTTP 403/429,
records successes in .imported_parts and restores components.txt afterwards."""
import argparse, os, random, shutil, subprocess, sys, time
from pathlib import Path


def project_root() -> Path:
    """Return the KiCad project folder that owns this script."""
    script_dir = Path(__file__).resolve().parent
    root = script_dir.parent if script_dir.name == "scripts" else script_dir
    if not any(root.glob("*.kicad_pro")):
        sys.exit(
            f"Error: no .kicad_pro found in {root}. Run the copy in <project>/scripts/."
        )
    return root


os.chdir(project_root())

PARTS, BACKUP, DONE = Path("components.txt"), Path("components.txt.bak"), Path(".imported_parts")
BACKOFF = [120, 600]          # seconds to wait after a block, then give up

ap = argparse.ArgumentParser()
ap.add_argument("--start-at", help="skip all parts listed before this one")
ap.add_argument("--delay", type=float, default=15, help="seconds between parts")
args = ap.parse_args()

importer = Path(__file__).resolve().parent / "import_lcsc.py"
if not PARTS.is_file():
    sys.exit("components.txt not found: run from the project root")
if BACKUP.exists():
    sys.exit("components.txt.bak exists from an interrupted run: restore it with "
             "'mv components.txt.bak components.txt' and retry")

parts = list(dict.fromkeys(PARTS.read_text().split()))
if args.start_at:
    if args.start_at not in parts:
        sys.exit(f"{args.start_at} is not in components.txt")
    parts = parts[parts.index(args.start_at):]
done = set(DONE.read_text().split()) if DONE.exists() else set()
todo = [p for p in parts if p not in done]
print(f"{len(todo)} parts to import")

failed, blocked = [], False
shutil.copy(PARTS, BACKUP)
try:
    for i, part in enumerate(todo, 1):
        waits = list(BACKOFF)
        while True:
            PARTS.write_text(part + "\n")
            r = subprocess.run([sys.executable, str(importer)], capture_output=True, text=True)
            out = r.stdout + r.stderr
            if f"Successfully imported {part}" in out:
                print(f"[{i}/{len(todo)}] OK      {part}")
                with DONE.open("a") as f:
                    f.write(part + "\n")
            elif "HTTP Error 403" in out or "HTTP Error 429" in out:
                if waits:
                    w = waits.pop(0)
                    print(f"[{i}/{len(todo)}] blocked {part}: waiting {w}s")
                    time.sleep(w)
                    continue
                blocked = True
            else:
                print(f"[{i}/{len(todo)}] FAILED  {part}\n{out.strip()}")
                failed.append(part)
            break
        if blocked:
            print("Still blocked. Stopping; try again in a few hours.")
            break
        if i < len(todo):
            time.sleep(args.delay + random.uniform(0, 5))
finally:
    shutil.move(BACKUP, PARTS)

done = set(DONE.read_text().split()) if DONE.exists() else set()
print("Not yet imported:", " ".join(p for p in parts if p not in done) or "none")
if failed:
    print("Failed for other reasons:", " ".join(failed))
