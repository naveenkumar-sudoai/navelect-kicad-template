import subprocess
import os
import sys

COMPONENTS_FILE = "components.txt"
PROJECT_NAME = "Navelect_Board"
LIB_DIR = "libs"

def main():
    os.makedirs(f"{LIB_DIR}/{PROJECT_NAME}.pretty", exist_ok=True)
    os.makedirs(f"{LIB_DIR}/{PROJECT_NAME}.3dshapes", exist_ok=True)
    
    if not os.path.exists(COMPONENTS_FILE):
        print(f"Error: {COMPONENTS_FILE} not found.")
        sys.exit(1)
        
    with open(COMPONENTS_FILE, 'r') as f:
        lcsc_ids = [line.strip() for line in f if line.strip()]

    print(f"Found {len(lcsc_ids)} components to import.")

    for lcsc_id in lcsc_ids:
        print(f"Importing {lcsc_id}...")
        output_prefix = f"{LIB_DIR}/{PROJECT_NAME}"
        cmd = [
            "easyeda2kicad",
            "--full",
            f"--lcsc_id={lcsc_id}",
            f"--output={output_prefix}",
            "--overwrite"
        ]
        
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"  Successfully imported {lcsc_id}")
        except subprocess.CalledProcessError as e:
            print(f"  Failed to import {lcsc_id}. Error: {e.stderr.decode()}")
        except FileNotFoundError:
            print("  Error: 'easyeda2kicad' command not found. Make sure it is installed.")
            sys.exit(1)

if __name__ == "__main__":
    main()
