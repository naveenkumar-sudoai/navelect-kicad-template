#!/bin/bash
# Usage: ./new_project.sh <NewProjectName> <DestinationFolder>

# The correct path where your .kicad_pro and sym-lib-table live
TEMPLATE_DIR="$HOME/PROJECTS/navelect-kicad-template/template_files"
PROJECT_NAME=$1
DEST_DIR=$2

if [ -z "$PROJECT_NAME" ] || [ -z "$DEST_DIR" ]; then
    echo "Usage: ./new_project.sh <NewProjectName> <DestinationFolder>"
    exit 1
fi

# Create the new folder and copy everything (including libs folder)
mkdir -p "$DEST_DIR/$PROJECT_NAME"
cp -r "$TEMPLATE_DIR/"* "$DEST_DIR/$PROJECT_NAME/"

# Clean up lock/history files from the copy
rm -rf "$DEST_DIR/$PROJECT_NAME/.history" "$DEST_DIR/$PROJECT_NAME/"*.lck

# Go to the new folder and rename the template files
cd "$DEST_DIR/$PROJECT_NAME"
for file in navelect_template.*; do
    if [ -f "$file" ]; then
        mv "$file" "${file/navelect_template/$PROJECT_NAME}"
    fi
done

echo "✅ Project '$PROJECT_NAME' created successfully at '$DEST_DIR/$PROJECT_NAME'"
