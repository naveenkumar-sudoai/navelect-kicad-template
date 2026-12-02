#!/bin/bash
# Usage: ./new_project.sh <NewProjectName> <DestinationFolder>

TEMPLATE_DIR="$HOME/PROJECTS/navelect-kicad-template/template_files/navelect_template"
PROJECT_NAME=$1
DEST_DIR=$2

if [ -z "$PROJECT_NAME" ] || [ -z "$DEST_DIR" ]; then
    echo "Usage: ./new_project.sh <NewProjectName> <DestinationFolder>"
    exit 1
fi

# Create target folder
mkdir -p "$DEST_DIR/$PROJECT_NAME"

# Copy template
cp -r "$TEMPLATE_DIR/"* "$DEST_DIR/$PROJECT_NAME/"

# Rename files
cd "$DEST_DIR/$PROJECT_NAME"
for file in navelect_template.*; do
    if [ -f "$file" ]; then
        mv "$file" "${file/navelect_template/$PROJECT_NAME}"
    fi
done

echo "✅ Project '$PROJECT_NAME' created successfully at '$DEST_DIR/$PROJECT_NAME'"
