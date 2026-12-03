#!/bin/bash
# Usage: new_project.sh <NewProjectName> <DestinationFolder>
set -euo pipefail

# Template root = parent of the folder this script lives in
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE_ROOT="$(dirname "$SCRIPT_DIR")"
TEMPLATE_DIR="$TEMPLATE_ROOT/template_files"

PROJECT_NAME="${1:-}"
DEST_DIR="${2:-}"

if [ -z "$PROJECT_NAME" ] || [ -z "$DEST_DIR" ]; then
    echo "Usage: new_project.sh <NewProjectName> <DestinationFolder>"
    exit 1
fi

TARGET="$DEST_DIR/$PROJECT_NAME"

# Check everything before creating anything
[ -d "$TEMPLATE_DIR" ] || { echo "Error: missing $TEMPLATE_DIR"; exit 1; }
[ -f "$SCRIPT_DIR/import_lcsc.py" ] || { echo "Error: missing $SCRIPT_DIR/import_lcsc.py"; exit 1; }
[ ! -e "$TARGET" ] || { echo "Error: $TARGET already exists, not overwriting"; exit 1; }

# Copy template files, including hidden ones such as .gitignore
mkdir -p "$TARGET"
cp -r "$TEMPLATE_DIR/." "$TARGET/"

# Remove lock/history files from the copy
rm -rf "$TARGET/.history"
rm -f "$TARGET/"*.lck "$TARGET/".*.lck

# Add the import script, the parts list and the libs folder
mkdir -p "$TARGET/scripts" "$TARGET/libs"
cp "$SCRIPT_DIR/import_lcsc.py" "$TARGET/scripts/"
[ -f "$TARGET/components.txt" ] || touch "$TARGET/components.txt"

# Rename template files
cd "$TARGET"
for file in navelect_template.*; do
    if [ -f "$file" ]; then
        mv "$file" "${file/navelect_template/$PROJECT_NAME}"
    fi
done

echo "✅ Project '$PROJECT_NAME' created at '$TARGET'"
echo "Next: add LCSC numbers to components.txt, then run: python scripts/import_lcsc.py"
